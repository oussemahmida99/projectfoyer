package tn.esprit.gestionfoyer.controller;

import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.tags.Tag;
import lombok.RequiredArgsConstructor;
import org.springframework.web.bind.annotation.*;
import tn.esprit.gestionfoyer.entity.Chambre;
import tn.esprit.gestionfoyer.entity.TypeChambre;
import tn.esprit.gestionfoyer.service.IChambreService;

import java.util.List;

@RestController
@RequestMapping("/chambre")
@RequiredArgsConstructor
@Tag(name = "Gestion Chambre", description = "Endpoints pour la gestion des chambres")
public class ChambreRestController {

    private final IChambreService chambreService;

    @GetMapping("/all")
    @Operation(summary = "Récupérer toutes les chambres")
    public List<Chambre> getChambres() {
        return chambreService.retrieveAllChambres();
    }

    @GetMapping("/{id}")
    @Operation(summary = "Récupérer une chambre par ID")
    public Chambre getChambre(@PathVariable("id") Long id) {
        return chambreService.retrieveChambre(id);
    }

    @PostMapping("/add")
    @Operation(summary = "Ajouter une chambre")
    public Chambre addChambre(@RequestBody Chambre c) {
        return chambreService.addChambre(c);
    }

    @PutMapping("/update")
    @Operation(summary = "Mettre à jour une chambre")
    public Chambre updateChambre(@RequestBody Chambre c) {
        return chambreService.updateChambre(c);
    }

    @DeleteMapping("/delete/{id}")
    @Operation(summary = "Supprimer une chambre par ID")
    public void deleteChambre(@PathVariable("id") Long id) {
        chambreService.removeChambre(id);
    }

    @GetMapping("/par-bloc/{nomBloc}")
    @Operation(summary = "Récupérer les chambres par nom de bloc")
    public List<Chambre> getChambresParNomBloc(@PathVariable("nomBloc") String nomBloc) {
        return chambreService.getChambresParNomBloc(nomBloc);
    }

    @GetMapping("/par-type/{type}")
    @Operation(summary = "Récupérer les chambres par type (SIMPLE, DOUBLE, TRIPLE)")
    public List<Chambre> getChambresParType(@PathVariable("type") TypeChambre type) {
        return chambreService.getChambresParType(type);
    }

    @GetMapping("/non-reservees/{nomUniversite}/{type}")
    @Operation(summary = "Récupérer les chambres non réservées durant l'année universitaire actuelle par université et type")
    public List<Chambre> getChambresNonReserveParNomUniversiteEtTypeChambre(
            @PathVariable("nomUniversite") String nomUniversite,
            @PathVariable("type") TypeChambre type) {
        return chambreService.getChambresNonReserveParNomUniversiteEtTypeChambre(nomUniversite, type);
    }
}
