package tn.esprit.gestionfoyer.service;

import lombok.RequiredArgsConstructor;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import tn.esprit.gestionfoyer.DTO.ReservationResponseDto;
import tn.esprit.gestionfoyer.Mapper.ReservationMapper;
import tn.esprit.gestionfoyer.entity.Bloc;
import tn.esprit.gestionfoyer.entity.Chambre;
import tn.esprit.gestionfoyer.entity.Etudiant;
import tn.esprit.gestionfoyer.entity.Reservation;
import tn.esprit.gestionfoyer.entity.TypeChambre;
import tn.esprit.gestionfoyer.repository.BlocRepository;
import tn.esprit.gestionfoyer.repository.ChambreRepository;
import tn.esprit.gestionfoyer.repository.EtudiantRepository;
import tn.esprit.gestionfoyer.repository.ReservationRepository;

import java.time.LocalDate;
import java.time.ZoneId;
import java.util.ArrayList;
import java.util.Date;
import java.util.List;

@Service
@RequiredArgsConstructor
@SuppressWarnings("null")
public class ReservationServiceImpl implements IReservationService {

    private final ReservationRepository reservationRepository;
    private final ChambreRepository chambreRepository;
    private final EtudiantRepository etudiantRepository;
    private final BlocRepository blocRepository;
    private final ReservationMapper reservationMapper;

    @Override
    public List<Reservation> retrieveAllReservation() {
        return reservationRepository.findAll();
    }

    @Override
    @Transactional(readOnly = true)
    public List<ReservationResponseDto> retrieveAllReservationsDto() {
        return reservationRepository.findAll().stream()
                .map(res -> {
                    Chambre chambre = chambreRepository.findByReservationId(res.getIdReservation()).orElse(null);
                    return reservationMapper.toResponseDto(res, chambre);
                })
                .toList();
    }

    @Override
    @Transactional(readOnly = true)
    public List<ReservationResponseDto> getReservationsByEtudiantCin(Long cinEtudiant) {
        Etudiant etudiant = etudiantRepository.findFirstByCin(cinEtudiant).orElse(null);
        if (etudiant == null) {
            return List.of();
        }
        return reservationRepository.findAll().stream()
                .filter(res -> res.getEtudiants() != null && res.getEtudiants().stream()
                        .anyMatch(e -> cinEtudiant.equals(e.getCin())))
                .map(res -> {
                    Chambre chambre = chambreRepository.findByReservationId(res.getIdReservation()).orElse(null);
                    return reservationMapper.toResponseDto(res, chambre);
                })
                .toList();
    }

    @Override
    public Reservation addReservation(Reservation res) {
        return reservationRepository.save(res);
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
    public void removeReservation(String idReservation) {
        reservationRepository.deleteById(idReservation);
    }

    private int getMaxCapacite(TypeChambre typeC) {
        if (typeC == null) return 0;
        return switch (typeC) {
            case SIMPLE -> 1;
            case DOUBLE -> 2;
            case TRIPLE -> 3;
        };
    }

    @Override
    @Transactional
    public Reservation ajouterReservation(Long idBloc, Long cinEtudiant) {
        Bloc bloc = blocRepository.findById(idBloc).orElse(null);
        Etudiant etudiant = etudiantRepository.findFirstByCin(cinEtudiant).orElse(null);

        if (bloc == null || etudiant == null) {
            return null;
        }

        List<Chambre> chambres = chambreRepository.findByBlocIdBloc(idBloc);
        if (chambres == null || chambres.isEmpty()) {
            return null;
        }

        LocalDate now = LocalDate.now();
        int currentYear = now.getYear();

        Chambre availableChambre = null;
        Reservation existingYearRes = null;

        for (Chambre c : chambres) {
            int maxCap = getMaxCapacite(c.getTypeC());
            int occupiedCount = 0;
            Reservation activeResForYear = null;

            if (c.getReservations() != null) {
                for (Reservation r : c.getReservations()) {
                    if (Boolean.TRUE.equals(r.getEstValide())
                            && r.getAnneeUniversitaire() != null
                            && r.getAnneeUniversitaire().getYear() == currentYear) {
                        int studentsInRes = (r.getEtudiants() != null) ? r.getEtudiants().size() : 0;
                        occupiedCount += Math.max(studentsInRes, 1);
                        activeResForYear = r;
                    }
                }
            }

            if (occupiedCount < maxCap) {
                availableChambre = c;
                existingYearRes = activeResForYear;
                break;
            }
        }

        if (availableChambre == null) {
            return null;
        }

        String idRes = availableChambre.getNumeroChambre() + "-" + bloc.getNomBloc() + "-" + currentYear;
        Reservation reservation = (existingYearRes != null)
                ? existingYearRes
                : reservationRepository.findById(idRes).orElse(null);

        if (reservation == null) {
            reservation = new Reservation();
            reservation.setIdReservation(idRes);
            reservation.setAnneeUniversitaire(now);
            reservation.setEtudiants(new ArrayList<>());
        }

        reservation.setEstValide(true);
        if (reservation.getEtudiants() == null) {
            reservation.setEtudiants(new ArrayList<>());
        }
        if (!reservation.getEtudiants().contains(etudiant)) {
            reservation.getEtudiants().add(etudiant);
        }

        Reservation savedReservation = reservationRepository.save(reservation);

        if (availableChambre.getReservations() == null) {
            availableChambre.setReservations(new ArrayList<>());
        }
        if (!availableChambre.getReservations().contains(savedReservation)) {
            availableChambre.getReservations().add(savedReservation);
            chambreRepository.save(availableChambre);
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
            if (Boolean.TRUE.equals(res.getEstValide())
                    && res.getEtudiants() != null
                    && res.getEtudiants().contains(etudiant)) {
                res.setEstValide(false);
                res.getEtudiants().remove(etudiant);

                // Désaffecter la chambre associée (libère sa capacité)
                chambreRepository.findByReservationId(res.getIdReservation()).ifPresent(chambre -> {
                    chambre.getReservations().remove(res);
                    chambreRepository.save(chambre);
                });

                return reservationRepository.save(res);
            }
        }
        return null;
    }

    @Override
    public List<Reservation> getReservationParAnneeUniversitaireEtNomUniversite(Date anneeUniversite, String nomUniversite) {
        if (anneeUniversite == null || nomUniversite == null || nomUniversite.isBlank()) {
            return List.of();
        }
        int year = anneeUniversite.toInstant()
                .atZone(ZoneId.systemDefault())
                .toLocalDate()
                .getYear();
        return reservationRepository.findByAnneeUniversitaireAndNomUniversite(year, nomUniversite);
    }
}
