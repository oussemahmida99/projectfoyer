package tn.esprit.gestionfoyer.controller;

import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.tags.Tag;
import lombok.RequiredArgsConstructor;
import org.springframework.web.bind.annotation.*;
import tn.esprit.gestionfoyer.entity.Foyer;
import tn.esprit.gestionfoyer.service.IFoyerService;

import java.util.List;

@RestController
@RequestMapping("/foyer")
@RequiredArgsConstructor
@Tag(name = "Gestion Foyer", description = "Endpoints pour la gestion des foyers")
public class FoyerRestController {

    private final IFoyerService foyerService;

    @GetMapping("/all")
    @Operation(summary = "Récupérer tous les foyers")
    public List<Foyer> getFoyers() {
        return foyerService.retrieveAllFoyers();
    }

    @GetMapping("/{id}")
    @Operation(summary = "Récupérer un foyer par son ID")
    public Foyer getFoyer(@PathVariable("id") Long id) {
        return foyerService.retrieveFoyer(id);
    }

    @PostMapping("/add")
    @Operation(summary = "Ajouter un foyer")
    public Foyer addFoyer(@RequestBody Foyer f) {
        return foyerService.addFoyer(f);
    }

    @PutMapping("/update")
    @Operation(summary = "Mettre à jour un foyer")
    public Foyer updateFoyer(@RequestBody Foyer f) {
        return foyerService.updateFoyer(f);
    }

    @DeleteMapping("/delete/{id}")
    @Operation(summary = "Supprimer un foyer par son ID")
    public void deleteFoyer(@PathVariable("id") Long id) {
        foyerService.removeFoyer(id);
    }

    @PostMapping({"/ajouter-et-affecter/{idUniversite}", "/add-affecter/{idUniversite}"})
    @Operation(summary = "Ajouter un foyer et l'affecter directement à une université")
    public Foyer ajouterFoyerEtAffecterAUniversite(@RequestBody Foyer foyer, @PathVariable("idUniversite") Long idUniversite) {
        return foyerService.ajouterFoyerEtAffecterAUniversite(foyer, idUniversite);
    }
}
