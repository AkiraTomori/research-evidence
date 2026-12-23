# Bộ kiểm deterministic cho Spring Cloud (microSecEnD), thăm dò (2026-12-23)

Trạng thái: `Exploring`. Người làm: agent (Claude). **Chưa có người duyệt** luật, ánh xạ hay bảng kiểm mẫu. Chưa có gì được chốt.

Mục đích: kiểm cạnh của GT microSecEnD đã làm sạch (`wp03/microsecend_clean/`, quy ước A→B = A gọi/phụ thuộc B) bằng bằng chứng trong code và config, kể cả repo Spring Cloud Config riêng (C1). Bộ kiểm này tách khỏi `pilot/gt/build_gt.py` và không dùng gold standard ArDoCo. Không dùng LLM.

## Cách chạy

```
cd kham-pha/architecture-recovery/spring-verifier
python3 -I scripts/fetch_config_repos.py                     # clone repo config vào artifacts/config_repos/ + manifest.json (SHA)
python3 -I scripts/spring_verifier.py --apps dev             # 3 app dev, có repo config  -> out/dev_cfg/
python3 -I scripts/spring_verifier.py --apps dev --no-config-repo   # -> out/dev_nocfg/
python3 -I scripts/spring_verifier.py --apps test            # 14 app, chỉ chạy sau khi đóng băng -> out/test_cfg/
python3 -I scripts/spring_verifier.py --apps test --no-config-repo  # -> out/test_nocfg/
python3 -I scripts/sample_check.py                           # chọn mẫu kiểm tay (seed 20261223)
```

Mỗi app có một `out/<tag>/<app>.json` (ánh xạ node, mọi hit, trạng thái từng cạnh, cạnh code có mà GT không có, hit không giải được). `out/<tag>/summary.txt` là bảng tổng. Chạy lại cho ra y hệt (đã thử `diff -r` trên dev). Toàn bộ 17 app chạy dưới 1 giây.

Đóng băng: [prereg_sha256.txt](prereg_sha256.txt) ghi SHA-256 của `spring_verifier.py`, `rules.json`, `fetch_config_repos.py` và `artifacts/config_repos/manifest.json`, tạo **trước** lần chạy duy nhất trên 14 app (đã kiểm `shasum -c` ngay trước khi chạy). Sau lần chạy đó không sửa luật; lỗi thấy được ghi ở mục "Điểm gãy".

## Luật (xem thêm docstring và [rules.json](scripts/rules.json))

**Module và chủ sở hữu file (M1).** Module là thư mục có `pom.xml`/`build.gradle` kèm `src/main`, hoặc có `Dockerfile`, hoặc là build context của một service docker-compose. Service compose chỉ có `image:` thành module giả `compose:<svc>`; thư mục được mount qua `volumes` thuộc về service đó. File thuộc module có đường dẫn dài nhất chứa nó. Tên của module gồm: tên thư mục, `artifactId`, `spring.application.name` (mọi file cấu hình Spring trong module), tên service compose, `container_name`, `hostname`, tên image.

**Gán node GT (M2/M3).** Chuẩn hóa tên (lower, tách camelCase, ký tự lạ → `_`). Thử lần lượt: M2a trùng khớp; M2b bỏ hết ký tự không phải chữ số; M2c bỏ các token chung (`service`, `server`, `webservice`…); M2d token của node là tập con, phải duy nhất. Không khớp thì M3: tên node chứa từ khóa vai trò (`mongo`, `rabbit`, `github`, `external`…) → node giả chỉ làm đích. Còn lại là `unmapped`.

**Giải đích (R).** R0 tên service compose; R1 alias (mọi tên của module đã gán); R2 `localhost`/IP + cổng → module duy nhất có `server.port` hoặc cổng compose đó; R3 theo vai trò: module có marker phía server (`@EnableEurekaServer`, `@EnableConfigServer`, `@EnableAuthorizationServer`, dependency `config-server`, image `rabbitmq`…), phải duy nhất; R4 vai trò dự phòng khi host là localhost không khớp cổng; R5 host ngoài (FQDN) → node `external*`/`github*` duy nhất; R6 topic dùng chung.

**Bộ phát hiện (E), bên gọi = node sở hữu file.** Tier `explicit`: địa chỉ hoặc tên cụ thể. Tier `marker`: annotation, dependency, API; đích giải theo vai trò. Tier `compose`: bằng chứng yếu hơn.
- E1 cấu hình Spring (yml/properties, mọi profile): URL trong giá trị (eureka `defaultZone`, `spring.cloud.config.uri`, `spring.config.import`, zipkin `baseUrl`, oauth2 `userInfoUri`/`tokenUri`…); JDBC/mongo/redis/amqp URI; giá trị host trần cho khóa kết thúc bằng `host`, `bootstrap-servers`, `brokers`, `zk-nodes`, `serviceId`…; route Zuul (`url` > `serviceId` > `location` > tên route); Spring Cloud Gateway `lb://`; `<client>.ribbon.listOfServers`; `config.server.git.uri` → node github. Placeholder `${k:default}` giải bằng khóa trong cùng module, nếu không có thì lấy default.
- E2 code Java/Kotlin/Groovy (đã bỏ comment): URL trong chuỗi `http(s)://`, `lb://` (kể cả chuỗi ghép đơn giản, chỉ lấy phần literal chứa host); `@FeignClient(name|value|url)`; annotation `@EnableEurekaClient`/`@EnableDiscoveryClient` → discovery, `@EnableOAuth2Sso`/`@EnableOAuth2Client`/`@EnableResourceServer` → auth, `@KafkaListener`/`@RabbitListener`; API `KafkaTemplate`, `RabbitTemplate`, `MongoTemplate`, `RedisTemplate`…; `@EnableBinding`/`@StreamListener` → broker theo binder dependency. E2-doc: file Swagger/OpenAPI không sinh hit tới host ngoài.
- E3 dependency (pom/gradle): eureka client, config client, sleuth-zipkin, bus-amqp/kafka, stream binder, spring-kafka, data-mongodb/redis, driver postgres/mysql, admin client, logstash encoder.
- E4 docker-compose (tier compose): `links`, `depends_on`, `environment` (đổi `SPRING_KAFKA_BOOTSTRAP_SERVERS` → `spring.kafka.bootstrap.servers` rồi chạy E1), `logging.options.*-address` (syslog tới logstash qua cổng).
- E5 file khác: `proxy_pass`/`ProxyPass`/`BalancerMember` (nginx, apache), `hosts =>` của logstash, `<destination>` của logback, `prometheus*.yml`.
- E6 file trong `search-locations: classpath:/X` của config server, và file trong repo config: chủ được xác định theo tên file (`<app>[-profile].yml` → node có alias `<app>`). `application.yml` dùng chung → mọi config client. **S-shared:** hit từ file dùng chung chỉ giữ khi cùng cặp có hit tier marker.
- E7 topic Kafka/Rabbit: `send("t")` ở A và `@KafkaListener(topics="t")` ở B → hit A→B (tier marker, chỉ để báo cạnh thêm).

**Repo config (CR).** CR1 `config.server.git.uri` là URL GitHub → clone. CR2 đường dẫn cục bộ → thử `github.com/<owner app>/<đoạn cuối>`. CR4 chỉ đọc file ở gốc repo và trong `search-paths`. CR3 commit = commit cuối có ngày ≤ `pushed_at` của app trong `artifacts/apps/list.txt` (mốc snapshot WP02).

**Chấm (S).** Một cạnh GT A→B: `unmapped_node` nếu A hoặc B không gán được (kể cả node giả không có); `verified` nếu có hit A→B tier explicit/marker; `reverse_only` nếu chỉ có hit B→A tier explicit/marker; `weak_only` nếu chỉ có hit compose (ghi chiều và loại: `addr` = địa chỉ/biến môi trường/logging, `links` = links/depends_on); còn lại `no_evidence`. Trường `detail` tách `explicit` / `marker_only` / `+config_repo_only`.

### Luật thêm hoặc đổi sau khi thấy kết quả (trước khi đóng băng)

| Luật | Thấy ở đâu | Có xem GT/điểm không |
|---|---|---|
| CR2 (đường dẫn cục bộ → repo GitHub cùng owner) | callista (dev) mount `../blog-microservices-config` | GT dev |
| E5 nhận đuôi `.config` (logstash) | callista (dev): cạnh `logstash→elasticsearch` | GT dev |
| S-shared (lọc hit từ `application.yml` dùng chung) | callista (dev): cạnh thừa `auth_server→discovery_server` vì auth-server không có eureka | Điểm dev |
| CR4 search-paths | Danh sách file sau khi clone: apssouza22 trỏ `git.uri` về chính repo app | Không (chỉ dữ liệu clone của app test, không GT, không điểm) |
| E2-doc, `prometheus*.yml`, regex route gateway lồng (`gateway.server.webflux.routes`), `spring.config.import` → config | Đọc code (grep) các app khác để xem cú pháp | Không |

Trước khi đóng băng, agent có chạy phần trích xuất (không gán node GT, không chấm) trên 14 app để kiểm tra không lỗi runtime; chỉ in "ok".

## Repo config đã dùng (artifacts/config_repos/, tổng 3.3 MB, clone đầy đủ vì cần lịch sử để chọn commit)

| App | Repo config | Luật | Commit dùng (ngày) | HEAD hiện tại |
|---|---|---|---|---|
| anilallewar | anilallewar/microservices-basics-cloud-config | CR1 | bb574b2 (2020-11-23) | = |
| apssouza22 | apssouza22/java-microservice (chính repo app; `search-paths: config-data` không tồn tại ở commit này → 0 file) | CR1 | 9172a90 (2022-02-28) | = |
| callista (dev) | callistaenterprise/blog-microservices-config | CR2 | aaa315d (2017-07-30) | = |
| fernandoabcampos | fernandoabcampos/microservices-config (search-paths `MASTER`) | CR1 | bb5da24 (2016-06-18) | = |
| mdeket | mdeket/spring-cloud-example-config-repo | CR1 | bb2beee (2016-11-29) | = |
| rohitghatol | anilallewar/sample-config | CR1 | 543521b (2017-04-26) | = |
| shabbirdwd53 | shabbirdwd53/config-server | CR1 | d8d12a8 (2020-10-04) | = |
| spring-petclinic | spring-petclinic/spring-petclinic-microservices-config | CR1 | **127272c (2021-04-26)** | 4d2be48 (đã xóa Zipkin 2026-05-02) |
| jferrater | jferrater/ConfigData | CR1 | không còn trên GitHub | |
| callista | callistaenterprise/config-repo (CR2 từ `/config-repo`) | CR2 | không tồn tại | |

SHA đầy đủ trong `artifacts/config_repos/manifest.json`. Với petclinic, CR3 chọn 127272c (trước mốc 2022-10-12), **không phải** 5b18d48 mà WP02 dùng để khớp paper; cả hai đều còn Zipkin. Lưu ý thêm: thư mục app của petclinic và ewolff_microservice đang ở HEAD 2026-12 (`git rev-parse HEAD`: d7f2bb1, a2aed7d), không phải bản snapshot, nên code app và repo config lệch thời điểm.

## Kết quả

### Dev (3 app; luật được chỉnh trên tập này)

| | GT | verified | reverse_only | weak_only | no_evidence | unmapped |
|---|---|---|---|---|---|---|
| Có repo config | 59 | 40 | 0 | 15 | 1 | 3 |
| Không repo config | 59 | 38 | 0 | 15 | 3 | 3 |

Theo app (có repo config): koushikkothagal 6/6 verified; ewolff-kafka 6 verified, 4 weak (apache→3 service chỉ có `links`: file apache trong repo không còn `ProxyPass`; zookeeper↔kafka), 1 unmapped (`user`); callista 28 verified, 11 weak (10 cạnh X→logstash chỉ có syslog driver trong compose, kibana→elasticsearch chỉ có `depends_on`), 1 no_evidence (`turbine_server→monitor_dashboard`), 2 unmapped (`user`). 6 cạnh verified chỉ dựa vào marker (eureka/kafka dependency, annotation).

### 14 app chạy một lần sau đóng băng

| | GT | verified | reverse_only | weak_only | no_evidence | unmapped |
|---|---|---|---|---|---|---|
| Có repo config | 326 | 196 (60%) | 16 | 14 | 77 | 23 |
| Không repo config | 326 | 189 (58%) | 16 | 14 | 84 | 23 |

| App (có repo config) | GT | ver | rev | weak | none | unm |
|---|---|---|---|---|---|---|
| anilallewar | 29 | 26 | 0 | 0 | 3 | 0 |
| apssouza22 | 46 | 8 | 2 | 4 | 32 | 0 |
| ewolff_microservice | 12 | 5 | 0 | 0 | 6 | 1 |
| fernandoabcampos | 23 | 21 | 0 | 0 | 1 | 1 |
| georgwittberger | 5 | 1 | 0 | 0 | 0 | 4 |
| jferrater | 16 | 16 | 0 | 0 | 0 | 0 |
| mdeket | 17 | 11 | 1 | 0 | 2 | 3 |
| mudigal | 32 | 11 | 0 | 5 | 14 | 2 |
| piomin | 12 | 6 | 0 | 0 | 0 | 6 |
| rohitghatol | 26 | 22 | 0 | 0 | 2 | 2 |
| shabbirdwd53 | 17 | 14 | 0 | 0 | 3 | 0 |
| spring-petclinic | 28 | 10 | 9 | 0 | 8 | 1 |
| sqshq_piggymetrics | 35 | 28 | 0 | 0 | 5 | 2 |
| yidongnan | 28 | 17 | 4 | 5 | 1 | 1 |

Trong 196 cạnh verified, có **3 cạnh sai do ánh xạ** (`user→auth_server` ở anilallewar và rohitghatol, `user→eureka_server` ở apssouza: node `user` bị gán nhầm vào `user-webservice`/`user-service`, xem Điểm gãy). Repo config thêm 7 cạnh verified (anilallewar 1, fernandoabcampos 3, rohitghatol 2, petclinic 1) và đổi 28 cạnh từ `marker_only` lên `explicit`.

**reverse_only (16):** petclinic 9 (GT ghi `config_server→service`, `discovery_server→service`, `tracing_server→service`; code cho thấy service→config/discovery/zipkin), yidongnan 4 (`admin_dashboard→X`; code chỉ có admin client ở X, tức X đăng ký với admin), apssouza 2, mdeket 1. Đây là chỗ GT đã làm sạch và code lệch chiều; chưa ai xác nhận bên nào đúng, và mình không sửa GT.

### 21 cặp mơ hồ (luật định chiều không xác định được)

| | Dev (5) | Test (16) | Tổng |
|---|---|---|---|
| Code (explicit/marker) chọn đúng chiều GT đang giữ | 0 | 3 (`oauth→eureka_server`, `auth_server→webservice_registry`, `tracing_server→discovery_server`) | 3 |
| Code chỉ thấy chiều ngược | 0 | 2 (`eureka_service→config_service` ở mdeket, `zuul→admin_dashboard` ở yidongnan) | 2 |
| Chỉ compose, cùng chiều GT | 4 (X→logstash, callista) | 3 (consul cluster links, mudigal) | 7 |
| Chỉ compose, chiều ngược | 1 (`kafka→zookeeper`) | 1 (`kafka→zookeeper`, apssouza) | 2 |
| Không có bằng chứng | 0 | 7 | 7 |

Code phân định được chiều cho **5/21** cặp bằng bằng chứng mạnh, thêm 9 cặp nếu chấp nhận bằng chứng compose.

### Cạnh code có mà GT không có (không thêm vào GT)

Dev 8: 6 cạnh X→rabbitmq ở callista (Spring Cloud Bus: `bus-amqp` + `spring.rabbitmq.host` trong `application.yml` của repo config; khớp nhận xét WP03 rằng GT thiếu các cạnh này), 2 cạnh topic `order→invoicing`, `order→shipping` ở ewolff-kafka. Test 25, trong đó **11 là sản phẩm của lỗi ánh xạ `user`**; 14 còn lại gồm: 4 cạnh X→admin_server ở petclinic (admin client), 3 cạnh service→elasticsearch và 1 api_gateway→logstash ở mudigal (logstash.conf/logback nằm trong module service), `todo_infra→kafka`, `user_service→eureka_server`, `api_gateway→oauth` (apssouza), `comments_webservice→auth_server` (anilallewar), `monitor_dashboard→rabbitmq` (fernandoabcampos), `notification_service→external_website` (piggymetrics; thật ra là host SMTP bị giải nhầm sang node external). Danh sách đầy đủ trong `extra_code_edges` của từng JSON.

### Code2DFD bỏ sót (nhóm C1, C6, bản hiện tại) – bộ kiểm này thấy được bao nhiêu

Ghép theo cặp không hướng với GT đã làm sạch.

| Nhóm | Dev, có/không repo config | 14 app, có repo config | 14 app, không repo config |
|---|---|---|---|
| C1 repo config riêng (5 dev + 28 test) | verified 5/5 · 3/5 | verified 17, reverse 3, no_evidence 3, unmapped 4, không có cặp trong GT sạch 1 | verified 10, reverse 3, no_evidence 10, unmapped 4, 1 |
| C6 config_addr (9 + 3) | weak_only 9 (syslog driver compose) | verified 2, no_evidence 1 | như cột trái |
| C6 http_call (3 + 8) | verified 3 | verified 6, weak 1, no_evidence 1 | như cột trái |
| C6 annotation (1 + 5) | verified 1 | verified 3, no_evidence 2 | như cột trái |
| C6 messaging (3 + 2) | verified 3 | verified 1, no_evidence 1 | như cột trái |
| C6 other (0 + 1) | | weak 1 | |

Tổng: C1 thấy được (verified hoặc reverse) 25/33 khi có repo config (5 dev + 20 test), 16/33 khi không có. C6 thấy được (verified) 19/35 (dev 7, test 12); thêm 11 cạnh chỉ có bằng chứng compose (9 cạnh syslog của callista, 2 ở test). Số dev là trên tập đã chỉnh luật nên không phải số độc lập.

## Kiểm mẫu (agent tự kiểm, chưa có người duyệt)

Bảng: [out/sample_check.tsv](out/sample_check.tsv). Seed 20261223, mẫu lấy từ `out/test_cfg` bằng `scripts/sample_check.py` (viết sau đóng băng; chỉ chọn mẫu, không phải luật nên không nằm trong prereg).
- 15 hit của cạnh verified: **15/15 đúng** (2 hit chỉ ở mức marker: `@EnableResourceServer`, `@EnableOAuth2Client`).
- 10 cạnh no_evidence: **5 đúng là không có bằng chứng** (2 trong số đó đúng kết quả nhưng sai nguyên nhân: node `user` bị gán nhầm, lẽ ra là unmapped), **5 sai, tức bộ kiểm bỏ sót** bằng chứng có thật: config server petclinic không có chủ (N01), tên `admin`/`config` nhập nhằng ở apssouza (N02, N08), filebeat → `elk` (N04), 4 mongo dùng chung build context ở piggymetrics (N07).

Mẫu nhỏ, nhưng cho thấy: hit verified đáng tin; nhãn no_evidence thì không (khoảng một nửa trong mẫu là bộ kiểm bỏ sót).

## Điểm gãy (thấy sau đóng băng, không vá)

1. **Node `user` bị gán nhầm (M2c).** Bỏ token chung "service"/"webservice" khiến `user` khớp `user-service`/`user-webservice` ở anilallewar, apssouza, mdeket, rohitghatol, shabbirdwd53: 3 cạnh verified sai, 11 cạnh "thừa" sai, và alias của module đó nhập nhằng nên `api_gateway→user_*` thành no_evidence. Trên dev không lộ vì ở đó `user` không có module trùng tên.
2. **M1 gom `spring.application.name` từ thư mục native của config server** (apssouza: `config-server/src/main/resources/offline-repository/*.yml`). Module config-server mang tên của mọi service, nên nhiều node ánh xạ thêm vào config-server và alias `admin`, `config`, `user`… nhập nhằng. Đây là nguyên nhân chính của 32 no_evidence ở apssouza.
3. **Service compose dùng `image:` thay vì `build:`** (petclinic): node `config_server` gán vào `compose:config-server`, module `spring-petclinic-config-server` không có node, file `application.yml` có `git.uri` không có chủ → `config_server→github_repository` no_evidence. Tên image (`springcommunity/spring-petclinic-config-server`) trùng tên thư mục nhưng luật không nối.
4. **Nhiều service compose dùng chung một build context** (piggymetrics: 4 mongo cùng `./mongodb`): alias nhập nhằng → 4 cạnh X→mongodb no_evidence dù `shared/<service>.yml` có host đúng.
5. **Tên host không trùng tên node:** filebeat gửi tới `elk:5044` (apssouza) trong khi node là `logstash`; SMTP host bị giải thành `external_website` (piggymetrics).
6. **Wiring ngầm không có tên:** Zuul dùng discovery locator (ewolff_microservice: `zuul→*` no_evidence), `@Value("${catalog.service.host:catalog}")` kèm `loadBalancer.choose("CATALOG")` (ewolff_microservice: `order→catalog/customer`). Luật không đọc default của `@Value` hay chuỗi trong `choose(...)`.
7. **Node không có code:** `database_*` (mdeket, piomin, rohitghatol), `mail_server`, `apache_server` (georgwittberger; thư mục `apache-configuration` không có Dockerfile), `customer_service` (piomin: bản clone paper dùng có service này, bản trong `artifacts/apps` không có), weave `scope` (mudigal, đọc docker socket).
8. **Lệch quy ước ở dashboard/admin:** GT ghi `admin_dashboard→X`, `hystrix_dashboard→X` (bên kéo dữ liệu), còn code chỉ có client ở X (đăng ký/đẩy) → reverse_only hoặc weak.
9. **Môi trường trôi:** petclinic và ewolff_microservice đang ở HEAD 2026-12; config repo chọn theo mốc 2021-04/2022. Repo `jferrater/ConfigData` đã mất (jferrater vẫn đạt 16/16 nhờ code trong repo).

## Giới hạn

- Parser YAML tự viết theo dòng (không có PyYAML trong `python3 -I`); bỏ qua block scalar, flow mapping, anchor. Không đọc k8s/helm manifest, `.env`, `Dockerfile ENV`.
- Mọi profile được gộp: một cạnh chỉ có ở profile `docker` vẫn tính.
- Tier marker (dependency/annotation) không chứng minh có lời gọi lúc chạy; `verified/marker_only` nên đọc là bằng chứng yếu hơn `explicit`.
- Hit compose (kể cả syslog driver có địa chỉ cụ thể) được xếp `weak_only` theo yêu cầu; 10 cạnh X→logstash của callista nằm ở đây.
- Số dev đã được dùng để chỉnh luật. Số 14 app là lần chạy duy nhất sau đóng băng, nhưng trước đó agent đã đọc code (không đọc GT) của các app này để xem cú pháp, và đã chạy thử phần trích xuất không chấm.
- Kiểm mẫu do agent tự làm; cần người thứ hai duyệt `out/sample_check.tsv`, luật M2 và luật định chiều.
