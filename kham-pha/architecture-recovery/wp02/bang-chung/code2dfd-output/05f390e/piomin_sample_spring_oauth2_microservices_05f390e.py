from codeable_models import CClass, CBundle, add_links, CStereotype, CMetaclass, CEnum, CAttribute 
from metamodels.microservice_dfds_metamodel import * 
from plant_uml_renderer import PlantUMLGenerator 
plantuml_path = "../../plantuml.jar" 
output_directory = "." 
model_name = "piomin_sample-spring-oauth2-microservices_05f390e"
auth_server = CClass(service, "auth-server", stereotype_instances = [resource_server, authorization_server, infrastructural], tagged_values = {'Port': 9999, 'Authorization Server': 'Spring OAuth2'})
discovery_server = CClass(service, "discovery-server", stereotype_instances = [service_discovery, infrastructural], tagged_values = {'Port': 8761, 'Service Discovery': 'Eureka'})
account_service = CClass(service, "account-service", stereotype_instances = [resource_server, internal], tagged_values = {'Port': 2222})
gateway_server = CClass(service, "gateway-server", stereotype_instances = [gateway, load_balancer, token_server, basic_authentication, infrastructural], tagged_values = {'Gateway': 'Zuul', 'Load Balancer': 'Ribbon', 'Port': 8765})
database_auth_server = CClass(external_component, "database-auth-server", stereotype_instances = [plaintext_credentials, external_database, exitpoint, entrypoint], tagged_values = {'Username': 'default', 'Password': 'default', 'Database': 'MySQL'})
database_gateway_server = CClass(external_component, "database-gateway-server", stereotype_instances = [plaintext_credentials, external_database, exitpoint, entrypoint], tagged_values = {'Username': 'default', 'Password': 'default', 'Database': 'MySQL'})
user = CClass(external_component, "user", stereotype_instances = [exitpoint, entrypoint, user_stereotype])
add_links({database_auth_server: auth_server}, stereotype_instances = [plaintext_credentials_link, jdbc], tagged_values = {'Username': 'default', 'Password': 'default'})
add_links({database_gateway_server: gateway_server}, stereotype_instances = [plaintext_credentials_link, jdbc], tagged_values = {'Username': 'default', 'Password': 'default'})
add_links({discovery_server: gateway_server}, stereotype_instances = [restful_http])
add_links({auth_server: discovery_server}, stereotype_instances = [restful_http])
add_links({account_service: discovery_server}, stereotype_instances = [restful_http])
add_links({user: gateway_server}, stereotype_instances = [restful_http])
add_links({gateway_server: user}, stereotype_instances = [restful_http])
add_links({gateway_server: account_service}, stereotype_instances = [restful_http])
add_links({gateway_server: auth_server}, stereotype_instances = [restful_http])
add_links({gateway_server: gateway_server}, stereotype_instances = [restful_http, auth_provider])
model = CBundle(model_name, elements = gateway_server.class_object.get_connected_elements())
def run():
    generator = PlantUMLGenerator()
    generator.plant_uml_jar_path = plantuml_path
    generator.directory = output_directory
    generator.object_model_renderer.left_to_right = True
    generator.generate_object_models(model_name, [model, {}])
    print(f"Generated models in {generator.directory!s}/" + model_name)
if __name__ == "__main__":
    run()