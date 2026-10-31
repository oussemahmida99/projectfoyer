package tn.esprit.gestionfoyer.controller;

import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.tags.Tag;
import lombok.RequiredArgsConstructor;
import org.springframework.web.bind.annotation.*;
import tn.esprit.gestionfoyer.entity.Etudiant;
import tn.esprit.gestionfoyer.service.IEtudiantService;

import java.util.List;

@RestController
@RequestMapping("/etudiant")
@RequiredArgsConstructor
@Tag(name = "Gestion Etudiant", description = "Endpoints pour la gestion des étudiants")
public class EtudiantRestController {

    private final IEtudiantService etudiantService;

    @GetMapping("/all")
    @Operation(summary = "Récupérer tous les étudiants")
    public List<Etudiant> getEtudiants() {
        return etudiantService.retrieveAllEtudiants();
    }

    @GetMapping("/{id}")
    @Operation(summary = "Récupérer un étudiant par son ID")
    public Etudiant getEtudiant(@PathVariable("id") Long id) {
        return etudiantService.retrieveEtudiant(id);
    }

    @PostMapping("/add")
    @Operation(summary = "Ajouter un étudiant")
    public Etudiant addEtudiant(@RequestBody Etudiant e) {
        return etudiantService.addEtudiant(e);
    }

    @PostMapping("/add-all")
    @Operation(summary = "Ajouter une liste d'étudiants")
    public List<Etudiant> addEtudiants(@RequestBody List<Etudiant> etudiants) {
        return etudiantService.addEtudiants(etudiants);
    }

    @PutMapping("/update")
    @Operation(summary = "Mettre à jour un étudiant")
    public Etudiant updateEtudiant(@RequestBody Etudiant e) {
        return etudiantService.updateEtudiant(e);
    }

    @DeleteMapping("/delete/{id}")
    @Operation(summary = "Supprimer un étudiant par son ID")
    public void deleteEtudiant(@PathVariable("id") Long id) {
        etudiantService.removeEtudiant(id);
    }
}
