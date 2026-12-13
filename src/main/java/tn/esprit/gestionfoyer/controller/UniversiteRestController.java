package tn.esprit.gestionfoyer.controller;

import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.tags.Tag;
import lombok.RequiredArgsConstructor;
import org.springframework.web.bind.annotation.*;
import tn.esprit.gestionfoyer.entity.Universite;
import tn.esprit.gestionfoyer.service.IUniversiteService;

import java.util.List;

@RestController
@RequestMapping("/universite")
@RequiredArgsConstructor
@Tag(name = "Gestion Universite", description = "Endpoints pour la gestion des universités")
public class UniversiteRestController {

    private final IUniversiteService universiteService;

    @GetMapping("/all")
    @Operation(summary = "Récupérer toutes les universités")
    public List<Universite> getUniversites() {
        return universiteService.retrieveAllUniversities();
    }

    @GetMapping("/{id}")
    @Operation(summary = "Récupérer une université par son ID")
    public Universite getUniversite(@PathVariable("id") Long id) {
        return universiteService.retrieveUniversite(id);
    }

    @PostMapping("/add")
    @Operation(summary = "Ajouter une nouvelle université")
    public Universite addUniversite(@RequestBody Universite u) {
        return universiteService.addUniversite(u);
    }

    @PutMapping("/update")
    @Operation(summary = "Mettre à jour une université")
    public Universite updateUniversite(@RequestBody Universite u) {
        return universiteService.updateUniversite(u);
    }

    @DeleteMapping("/delete/{id}")
    @Operation(summary = "Supprimer une université par son ID")
    public void deleteUniversite(@PathVariable("id") Long id) {
        universiteService.removeUniversite(id);
    }

    @PutMapping("/affecter-foyer/{idFoyer}/{nomUniversite}")
    @Operation(summary = "Affecter un foyer à une université")
    public Universite affecterFoyerAUniversite(@PathVariable("idFoyer") Long idFoyer,
                                              @PathVariable("nomUniversite") String nomUniversite) {
        return universiteService.affecterFoyerAUniversite(idFoyer, nomUniversite);
    }

    @PutMapping({"/desaffecter-foyer/{idUniversite}", "/desaffecter/{idUniversite}"})
    @Operation(summary = "Désaffecter le foyer d'une université")
    public Universite desaffecterFoyerAUniversite(@PathVariable("idUniversite") Long idUniversite) {
        return universiteService.desaffecterFoyerAUniversite(idUniversite);
    }
}
