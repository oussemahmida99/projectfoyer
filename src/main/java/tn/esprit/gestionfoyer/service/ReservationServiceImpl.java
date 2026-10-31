package tn.esprit.gestionfoyer.service;

import lombok.RequiredArgsConstructor;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import tn.esprit.gestionfoyer.entity.Chambre;
import tn.esprit.gestionfoyer.entity.Etudiant;
import tn.esprit.gestionfoyer.entity.Reservation;
import tn.esprit.gestionfoyer.repository.ChambreRepository;
import tn.esprit.gestionfoyer.repository.EtudiantRepository;
import tn.esprit.gestionfoyer.repository.ReservationRepository;

import java.time.LocalDate;
import java.util.ArrayList;
import java.util.List;

@Service
@RequiredArgsConstructor
@SuppressWarnings("null")
public class ReservationServiceImpl implements IReservationService {

    private final ReservationRepository reservationRepository;
    private final ChambreRepository chambreRepository;
    private final EtudiantRepository etudiantRepository;

    @Override
    public List<Reservation> retrieveAllReservation() {
        return reservationRepository.findAll();
    }

    @Override
    public Reservation updateReservation(Reservation res) {
        return reservationRepository.save(res);
    }

    @Override
    public Reservation retrieveReservation(String idReservation) {
        return reservationRepository.findById(idReservation).orElse(null);
    }

    @Override
    @Transactional
    public Reservation ajouterReservation(Long idChambre, Long cinEtudiant) {
        Chambre chambre = chambreRepository.findById(idChambre).orElse(null);
        Etudiant etudiant = etudiantRepository.findFirstByCin(cinEtudiant).orElse(null);

        if (chambre == null || etudiant == null) {
            return null;
        }

        LocalDate now = LocalDate.now();
        String idRes = chambre.getNumeroChambre() + "-" +
                (chambre.getBloc() != null ? chambre.getBloc().getNomBloc() : "B") + "-" +
                now.getYear();

        Reservation reservation = reservationRepository.findById(idRes).orElse(null);
        if (reservation == null) {
            reservation = new Reservation();
            reservation.setIdReservation(idRes);
            reservation.setAnneeUniversitaire(now);
            reservation.setEstValide(true);
            reservation.setEtudiants(new ArrayList<>());
        }

        if (reservation.getEtudiants() == null) {
            reservation.setEtudiants(new ArrayList<>());
        }
        if (!reservation.getEtudiants().contains(etudiant)) {
            reservation.getEtudiants().add(etudiant);
        }
        Reservation savedReservation = reservationRepository.save(reservation);

        if (chambre.getReservations() == null) {
            chambre.setReservations(new ArrayList<>());
        }
        if (!chambre.getReservations().contains(savedReservation)) {
            chambre.getReservations().add(savedReservation);
            chambreRepository.save(chambre);
        }

        return savedReservation;
    }

    @Override
    @Transactional
    public Reservation annulerReservation(Long cinEtudiant) {
        Etudiant etudiant = etudiantRepository.findFirstByCin(cinEtudiant).orElse(null);
        if (etudiant == null) {
            return null;
        }

        for (Reservation res : reservationRepository.findAll()) {
            if (res.getEtudiants().contains(etudiant)) {
                res.getEtudiants().remove(etudiant);
                res.setEstValide(false);
                return reservationRepository.save(res);
            }
        }
        return null;
    }
}
