from codeable_models import CClass, CBundle, add_links, CStereotype, CMetaclass, CEnum, CAttribute 
from metamodels.microservice_dfds_metamodel import * 
from plant_uml_renderer import PlantUMLGenerator 
plantuml_path = "../../plantuml.jar" 
output_directory = "." 
model_name = "shabbirdwd53_Springboot-Microservice_e0faba5"
api_gateway = CClass(service, "api-gateway", stereotype_instances = [infrastructural, gateway, circuit_breaker], tagged_values = {'Circuit Breaker': 'Hystrix', 'Gateway': 'Spring Cloud Gateway', 'Port': 9191})
department_service = CClass(service, "department-service", stereotype_instances = [internal, local_logging], tagged_values = {'Endpoints': "['/departments/{id}', '/departments']", 'Logging Technology': 'Lombok', 'Port': 9001})
config_server = CClass(service, "config-server", stereotype_instances = [infrastructural, configuration_server], tagged_values = {'Port': 9296, 'Configuration Server': 'Spring Cloud Config'})
hystrix_dashboard = CClass(service, "hystrix-dashboard", stereotype_instances = [infrastructural, monitoring_dashboard], tagged_values = {'Port': 9295, 'Monitoring Dashboard': 'Hystrix'})
service_registry = CClass(service, "service-registry", stereotype_instances = [service_discovery, infrastructural], tagged_values = {'Port': 8761, 'Service Discovery': 'Eureka'})
user_service = CClass(service, "user-service", stereotype_instances = [internal, local_logging, load_balancer], tagged_values = {'Port': 9002, 'Endpoints': "['/users', '/users/{id}']", 'Logging Technology': 'Lombok', 'Load Balancer': 'Spring Cloud'})
zipkin_server = CClass(service, "zipkin-server", stereotype_instances = [infrastructural, tracing_server], tagged_values = {'Tracing Server': 'Zipkin'})
github_repository = CClass(external_component, "github-repository", stereotype_instances = [github_repository, entrypoint], tagged_values = {'URL': 'https://github.com/shabbirdwd53/config-server'})
user = CClass(external_component, "user", stereotype_instances = [user_stereotype, exitpoint, entrypoint])
add_links({github_repository: config_server}, stereotype_instances = [restful_http])
add_links({config_server: api_gateway}, stereotype_instances = [restful_http])
add_links({config_server: department_service}, stereotype_instances = [restful_http])
add_links({config_server: hystrix_dashboard}, stereotype_instances = [restful_http])
add_links({config_server: user_service}, stereotype_instances = [restful_http])
add_links({hystrix_dashboard: service_registry}, stereotype_instances = [restful_http])
add_links({service_registry: api_gateway}, stereotype_instances = [restful_http])
add_links({config_server: service_registry}, stereotype_instances = [restful_http])
add_links({department_service: service_registry}, stereotype_instances = [restful_http])
add_links({user_service: service_registry}, stereotype_instances = [restful_http, load_balanced_link], tagged_values = {'Load Balancer': 'Spring Cloud'})
add_links({user: api_gateway}, stereotype_instances = [restful_http])
add_links({api_gateway: user}, stereotype_instances = [restful_http])
add_links({api_gateway: user_service}, stereotype_instances = [restful_http])
add_links({api_gateway: department_service}, stereotype_instances = [restful_http])
model = CBundle(model_name, elements = zipkin_server.class_object.get_connected_elements())
def run():
    generator = PlantUMLGenerator()
    generator.plant_uml_jar_path = plantuml_path
    generator.directory = output_directory
    generator.object_model_renderer.left_to_right = True
    generator.generate_object_models(model_name, [model, {}])
    print(f"Generated models in {generator.directory!s}/" + model_name)
if __name__ == "__main__":
    run()