from codeable_models import CClass, CBundle, add_links, CStereotype, CMetaclass, CEnum, CAttribute 
from metamodels.microservice_dfds_metamodel import * 
from plant_uml_renderer import PlantUMLGenerator 
plantuml_path = "../../plantuml.jar" 
output_directory = "." 
model_name = "yidongnan_spring-cloud-netflix-example_3b86bf0"
service_a = CClass(service, "service-a", stereotype_instances = [circuit_breaker, internal, csrf_disabled], tagged_values = {'Port': 8080, 'Circuit Breaker': 'Hystrix'})
eureka_server = CClass(service, "eureka-server", stereotype_instances = [infrastructural, service_discovery, csrf_disabled], tagged_values = {'Service Discovery': 'Eureka', 'Port': 8761})
admin_dashboard = CClass(service, "admin-dashboard", stereotype_instances = [administration_server, infrastructural, csrf_disabled], tagged_values = {'Port': 8040, 'Administration Server': 'Spring Boot Admin'})
hystrix_dashboard = CClass(service, "hystrix-dashboard", stereotype_instances = [monitoring_dashboard, infrastructural, monitoring_server, csrf_disabled], tagged_values = {'Port': 8050, 'Monitoring Dashboard': 'Hystrix', 'Monitoring Server': 'Turbine'})
service_b = CClass(service, "service-b", stereotype_instances = [internal, csrf_disabled], tagged_values = {'Port': 8070})
zuul = CClass(service, "zuul", stereotype_instances = [load_balancer, gateway, infrastructural, csrf_disabled], tagged_values = {'Load Balancer': 'Ribbon', 'Gateway': 'Zuul', 'Port': 8060})
config_server = CClass(service, "config-server", stereotype_instances = [configuration_server, infrastructural, csrf_disabled], tagged_values = {'Configuration Server': 'Spring Cloud Config', 'Port': 8100})
zipkin = CClass(service, "zipkin", stereotype_instances = [infrastructural, tracing_server], tagged_values = {'Tracing Server': 'Zipkin', 'Port': 9411})
rabbitmq = CClass(service, "rabbitmq", stereotype_instances = [message_broker, infrastructural, tracing_server], tagged_values = {'Tracing Server': 'Zipkin', 'Port': 4369, 'Message Broker': 'RabbitMQ'})
user = CClass(external_component, "user", stereotype_instances = [entrypoint, user_stereotype, exitpoint])
add_links({config_server: service_a}, stereotype_instances = [restful_http])
add_links({config_server: service_b}, stereotype_instances = [restful_http])
add_links({config_server: rabbitmq}, stereotype_instances = [restful_http])
add_links({service_b: hystrix_dashboard}, stereotype_instances = [restful_http])
add_links({service_b: rabbitmq}, stereotype_instances = [restful_http])
add_links({service_b: zipkin}, stereotype_instances = [restful_http])
add_links({service_a: service_b}, stereotype_instances = [restful_http])
add_links({service_a: hystrix_dashboard}, stereotype_instances = [restful_http])
add_links({service_a: rabbitmq}, stereotype_instances = [restful_http])
add_links({service_a: zipkin}, stereotype_instances = [restful_http])
add_links({admin_dashboard: rabbitmq}, stereotype_instances = [restful_http])
add_links({admin_dashboard: service_a}, stereotype_instances = [restful_http])
add_links({admin_dashboard: service_b}, stereotype_instances = [restful_http])
add_links({admin_dashboard: zuul}, stereotype_instances = [restful_http])
add_links({admin_dashboard: hystrix_dashboard}, stereotype_instances = [restful_http])
add_links({zuul: service_a}, stereotype_instances = [restful_http])
add_links({zuul: rabbitmq}, stereotype_instances = [restful_http])
add_links({zuul: zipkin}, stereotype_instances = [restful_http])
add_links({eureka_server: zuul}, stereotype_instances = [restful_http])
add_links({config_server: eureka_server}, stereotype_instances = [restful_http])
add_links({hystrix_dashboard: eureka_server}, stereotype_instances = [restful_http])
add_links({service_a: eureka_server}, stereotype_instances = [restful_http])
add_links({service_b: eureka_server}, stereotype_instances = [restful_http])
add_links({admin_dashboard: eureka_server}, stereotype_instances = [restful_http])
add_links({user: zuul}, stereotype_instances = [restful_http])
add_links({zuul: user}, stereotype_instances = [restful_http])
model = CBundle(model_name, elements = rabbitmq.class_object.get_connected_elements())
def run():
    generator = PlantUMLGenerator()
    generator.plant_uml_jar_path = plantuml_path
    generator.directory = output_directory
    generator.object_model_renderer.left_to_right = True
    generator.generate_object_models(model_name, [model, {}])
    print(f"Generated models in {generator.directory!s}/" + model_name)
if __name__ == "__main__":
    run()