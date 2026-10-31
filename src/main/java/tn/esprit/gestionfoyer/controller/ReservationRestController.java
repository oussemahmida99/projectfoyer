package tn.esprit.gestionfoyer.controller;

import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.tags.Tag;
import lombok.RequiredArgsConstructor;
import org.springframework.web.bind.annotation.*;
import tn.esprit.gestionfoyer.entity.Reservation;
import tn.esprit.gestionfoyer.service.IReservationService;

import java.util.List;

@RestController
@RequestMapping("/reservation")
@RequiredArgsConstructor
@Tag(name = "Gestion Reservation", description = "Endpoints pour la gestion des réservations")
public class ReservationRestController {

    private final IReservationService reservationService;

    @GetMapping("/all")
    @Operation(summary = "Récupérer toutes les réservations")
    public List<Reservation> getReservations() {
        return reservationService.retrieveAllReservation();
    }

    @GetMapping("/{id}")
    @Operation(summary = "Récupérer une réservation par ID")
    public Reservation getReservation(@PathVariable("id") String id) {
        return reservationService.retrieveReservation(id);
    }

    @PutMapping("/update")
    @Operation(summary = "Mettre à jour une réservation")
    public Reservation updateReservation(@RequestBody Reservation res) {
        return reservationService.updateReservation(res);
    }

    @PostMapping("/ajouter/{idChambre}/{cinEtudiant}")
    @Operation(summary = "Ajouter une réservation pour un étudiant et une chambre")
    public Reservation ajouterReservation(@PathVariable("idChambre") Long idChambre,
                                          @PathVariable("cinEtudiant") Long cinEtudiant) {
        return reservationService.ajouterReservation(idChambre, cinEtudiant);
    }

    @DeleteMapping("/annuler/{cinEtudiant}")
    @Operation(summary = "Annuler la réservation d'un étudiant par son CIN")
    public Reservation annulerReservation(@PathVariable("cinEtudiant") Long cinEtudiant) {
        return reservationService.annulerReservation(cinEtudiant);
    }
}
