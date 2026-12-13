
package tn.esprit.gestionfoyer.controller;

import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.tags.Tag;
import lombok.RequiredArgsConstructor;

import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import tn.esprit.gestionfoyer.DTO.EtudiantRequestDto;
import tn.esprit.gestionfoyer.DTO.EtudiantResponseDto;
import tn.esprit.gestionfoyer.service.IEtudiantService;

import java.util.List;

@RestController
@RequestMapping("/etudiant")
@RequiredArgsConstructor
@Tag(name = "Gestion Etudiant", description = "Endpoints pour la gestion des étudiants")
public class EtudiantRestController {

    private final IEtudiantService etudiantService;

    // Retrieve all students
    @GetMapping("/all")
    @Operation(summary = "Récupérer tous les étudiants")
    public ResponseEntity<List<EtudiantResponseDto>> getEtudiants() {

        return ResponseEntity.ok(
                etudiantService.retrieveAllEtudiants());
    }

    // Retrieve student by ID
    @GetMapping("/{id}")
    @Operation(summary = "Récupérer un étudiant par son ID")
    public ResponseEntity<EtudiantResponseDto> getEtudiant(
            @PathVariable Long id) {

        return ResponseEntity.ok(
                etudiantService.retrieveEtudiant(id));
    }

    // Add one student
    @PostMapping("/add")
    @Operation(summary = "Ajouter un étudiant")
    public ResponseEntity<EtudiantResponseDto> addEtudiant(
            @RequestBody EtudiantRequestDto e) {

        EtudiantResponseDto saved = etudiantService.addEtudiant(e);

        return ResponseEntity.status(HttpStatus.CREATED).body(saved);
    }

    // Add multiple students
    @PostMapping("/add-all")
    @Operation(summary = "Ajouter une liste d'étudiants")
    public ResponseEntity<List<EtudiantResponseDto>> addEtudiants(
            @RequestBody List<EtudiantRequestDto> etudiants) {

        return ResponseEntity.status(HttpStatus.CREATED)
                .body(etudiantService.addEtudiants(etudiants));
    }

    // Update student
    @PutMapping("/update/{id}")
    @Operation(summary = "Mettre à jour un étudiant")
    public ResponseEntity<EtudiantResponseDto> updateEtudiant(
            @PathVariable Long id,
            @RequestBody EtudiantRequestDto e) {

        return ResponseEntity.ok(
                etudiantService.updateEtudiant(id, e));
    }

    // Delete student
    @DeleteMapping("/delete/{id}")
    @Operation(summary = "Supprimer un étudiant par son ID")
    public ResponseEntity<Void> deleteEtudiant(
            @PathVariable Long id) {

        etudiantService.removeEtudiant(id);

        return ResponseEntity.noContent().build();
    }
}
