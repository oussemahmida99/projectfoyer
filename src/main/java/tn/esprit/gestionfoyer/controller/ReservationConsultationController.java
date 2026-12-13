package tn.esprit.gestionfoyer.controller;

import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.tags.Tag;
import lombok.RequiredArgsConstructor;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.RestController;
import tn.esprit.gestionfoyer.DTO.ReservationResponseDto;
import tn.esprit.gestionfoyer.service.IReservationService;

import java.util.List;

@RestController
@RequiredArgsConstructor
@Tag(name = "Consultation Réservations (DTO)", description = "Endpoints DTO pour consulter les réservations")
public class ReservationConsultationController {

    private final IReservationService reservationService;

    @GetMapping("/retrieve-all-reservations")
    @Operation(summary = "Consulter toutes les réservations (ReservationResponseDto)")
    public List<ReservationResponseDto> retrieveAllReservations() {
        return reservationService.retrieveAllReservationsDto();
    }

    @GetMapping("/reservations/etudiant/{cinEtudiant}")
    @Operation(summary = "Consulter les réservations d'un étudiant par CIN (ReservationResponseDto)")
    public List<ReservationResponseDto> getReservationsByEtudiantCin(@PathVariable("cinEtudiant") Long cinEtudiant) {
        return reservationService.getReservationsByEtudiantCin(cinEtudiant);
    }
}
