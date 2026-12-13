package tn.esprit.gestionfoyer.service;

import tn.esprit.gestionfoyer.DTO.ReservationResponseDto;
import tn.esprit.gestionfoyer.entity.Reservation;
import java.util.Date;
import java.util.List;

public interface IReservationService {
    List<Reservation> retrieveAllReservation();
    List<ReservationResponseDto> retrieveAllReservationsDto();
    List<ReservationResponseDto> getReservationsByEtudiantCin(Long cinEtudiant);
    Reservation addReservation(Reservation res);
    Reservation updateReservation(Reservation res);
    Reservation retrieveReservation(String idReservation);
    void removeReservation(String idReservation);
    Reservation ajouterReservation(Long idBloc, Long cinEtudiant);
    Reservation annulerReservation(Long cinEtudiant);
    List<Reservation> getReservationParAnneeUniversitaireEtNomUniversite(Date anneeUniversite, String nomUniversite);
}
