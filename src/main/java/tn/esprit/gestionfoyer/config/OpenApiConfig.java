package tn.esprit.gestionfoyer.config;

import io.swagger.v3.oas.models.OpenAPI;
import io.swagger.v3.oas.models.info.Contact;
import io.swagger.v3.oas.models.info.Info;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

@Configuration
public class OpenApiConfig {

    @Bean
    public OpenAPI gestionFoyerOpenAPI() {
        return new OpenAPI()
                .info(new Info()
                        .title("Gestion de Foyer Universitaire API")
                        .description("API REST Spring Boot pour la gestion des foyers, blocs, chambres, réservations, étudiants et universités avec PostgreSQL")
                        .version("1.0.0")
                        .contact(new Contact()
                                .name("ESPRIT")
                                .email("contact@esprit.tn")));
    }
}
