from codeable_models import CClass, CBundle, add_links, CStereotype, CMetaclass, CEnum, CAttribute 
from metamodels.microservice_dfds_metamodel import * 
from plant_uml_renderer import PlantUMLGenerator 
plantuml_path = "../../plantuml.jar" 
output_directory = "." 
model_name = "georgwittberger_apache-spring-boot-microservice-example_5b97bd9"
product_service = CClass(service, "product-service", stereotype_instances = [internal], tagged_values = {'Port': 11081})
cart_service = CClass(service, "cart-service", stereotype_instances = [internal], tagged_values = {'Port': 11082})
content_service = CClass(service, "content-service", stereotype_instances = [internal], tagged_values = {'Port': 11080})
apache_server = CClass(service, "apache-server", stereotype_instances = [infrastructural, web_server], tagged_values = {'Web Server': 'Apache httpd'})
user = CClass(external_component, "user", stereotype_instances = [exitpoint, user_stereotype, entrypoint])
add_links({user: apache_server}, stereotype_instances = [restful_http])
add_links({apache_server: user}, stereotype_instances = [restful_http])
add_links({apache_server: product_service}, stereotype_instances = [restful_http])
add_links({apache_server: cart_service}, stereotype_instances = [restful_http])
add_links({apache_server: content_service}, stereotype_instances = [restful_http])
model = CBundle(model_name, elements = apache_server.class_object.get_connected_elements())
def run():
    generator = PlantUMLGenerator()
    generator.plant_uml_jar_path = plantuml_path
    generator.directory = output_directory
    generator.object_model_renderer.left_to_right = True
    generator.generate_object_models(model_name, [model, {}])
    print(f"Generated models in {generator.directory!s}/" + model_name)
if __name__ == "__main__":
    run()