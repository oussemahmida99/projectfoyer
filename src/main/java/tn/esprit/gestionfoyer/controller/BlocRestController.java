package tn.esprit.gestionfoyer.controller;

import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.tags.Tag;
import lombok.RequiredArgsConstructor;
import org.springframework.web.bind.annotation.*;
import tn.esprit.gestionfoyer.entity.Bloc;
import tn.esprit.gestionfoyer.service.IBlocService;

import java.util.List;

@RestController
@RequestMapping("/bloc")
@RequiredArgsConstructor
@Tag(name = "Gestion Bloc", description = "Endpoints pour la gestion des blocs")
public class BlocRestController {

    private final IBlocService blocService;

    @GetMapping("/all")
    @Operation(summary = "Récupérer tous les blocs")
    public List<Bloc> getBlocs() {
        return blocService.retrieveBlocs();
    }

    @GetMapping("/{id}")
    @Operation(summary = "Récupérer un bloc par son ID")
    public Bloc getBloc(@PathVariable("id") Long id) {
        return blocService.retrieveBloc(id);
    }

    @PostMapping("/add")
    @Operation(summary = "Ajouter un nouveau bloc")
    public Bloc addBloc(@RequestBody Bloc b) {
        return blocService.addBloc(b);
    }

    @PutMapping("/update")
    @Operation(summary = "Mettre à jour un bloc")
    public Bloc updateBloc(@RequestBody Bloc b) {
        return blocService.updateBloc(b);
    }

    @DeleteMapping("/delete/{id}")
    @Operation(summary = "Supprimer un bloc")
    public void deleteBloc(@PathVariable("id") Long id) {
        blocService.removeBloc(id);
    }

    @PutMapping("/affecter-chambres/{nomBloc}")
    @Operation(summary = "Affecter une liste de numéros de chambres à un bloc")
    public Bloc affecterChambresABloc(@RequestBody List<Long> numChambre, @PathVariable("nomBloc") String nomBloc) {
        return blocService.affecterChambresABloc(numChambre, nomBloc);
    }
}
