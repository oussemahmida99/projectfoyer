package tn.esprit.gestionfoyer.controller;

import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.tags.Tag;
import lombok.RequiredArgsConstructor;
import org.springframework.format.annotation.DateTimeFormat;
import org.springframework.web.bind.annotation.*;
import tn.esprit.gestionfoyer.DTO.ReservationResponseDto;
import tn.esprit.gestionfoyer.entity.Reservation;
import tn.esprit.gestionfoyer.service.IReservationService;

import java.util.Date;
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

    @PostMapping("/add")
    @Operation(summary = "Ajouter une réservation brute")
    public Reservation addReservation(@RequestBody Reservation res) {
        return reservationService.addReservation(res);
    }

    @PutMapping("/update")
    @Operation(summary = "Mettre à jour une réservation")
    public Reservation updateReservation(@RequestBody Reservation res) {
        return reservationService.updateReservation(res);
    }

    @DeleteMapping("/delete/{id}")
    @Operation(summary = "Supprimer une réservation par son ID")
    public void deleteReservation(@PathVariable("id") String id) {
        reservationService.removeReservation(id);
    }

    @PostMapping("/ajouter/{idBloc}/{cinEtudiant}")
    @Operation(summary = "Ajouter une réservation et l'affecter à une chambre disponible du bloc et à un étudiant")
    public Reservation ajouterReservation(@PathVariable("idBloc") Long idBloc,
                                          @PathVariable("cinEtudiant") Long cinEtudiant) {
        return reservationService.ajouterReservation(idBloc, cinEtudiant);
    }

    @DeleteMapping("/annuler/{cinEtudiant}")
    @Operation(summary = "Annuler la réservation d'un étudiant par son CIN et désaffecter la chambre")
    public Reservation annulerReservation(@PathVariable("cinEtudiant") Long cinEtudiant) {
        return reservationService.annulerReservation(cinEtudiant);
    }

    @GetMapping("/par-annee-et-universite/{anneeUniversite}/{nomUniversite}")
    @Operation(summary = "Afficher les réservations effectuées lors d'une année universitaire donnée pour une université")
    public List<Reservation> getReservationParAnneeUniversitaireEtNomUniversite(
            @PathVariable("anneeUniversite") @DateTimeFormat(pattern = "yyyy-MM-dd") Date anneeUniversite,
            @PathVariable("nomUniversite") String nomUniversite) {
        return reservationService.getReservationParAnneeUniversitaireEtNomUniversite(anneeUniversite, nomUniversite);
    }

    @GetMapping("/retrieve-all-reservations")
    @Operation(summary = "Consulter toutes les réservations (DTO)")
    public List<ReservationResponseDto> retrieveAllReservationsDto() {
        return reservationService.retrieveAllReservationsDto();
    }

    @GetMapping("/etudiant/{cinEtudiant}")
    @Operation(summary = "Consulter les réservations d'un étudiant par son CIN (DTO)")
    public List<ReservationResponseDto> getReservationsByEtudiantCin(@PathVariable("cinEtudiant") Long cinEtudiant) {
        return reservationService.getReservationsByEtudiantCin(cinEtudiant);
    }
}
