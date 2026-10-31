package tn.esprit.gestionfoyer.service;

import tn.esprit.gestionfoyer.entity.Reservation;
import java.util.List;

public interface IReservationService {
    List<Reservation> retrieveAllReservation();
    Reservation updateReservation(Reservation res);
    Reservation retrieveReservation(String idReservation);
    Reservation ajouterReservation(Long idChambre, Long cinEtudiant);
    Reservation annulerReservation(Long cinEtudiant);
}
