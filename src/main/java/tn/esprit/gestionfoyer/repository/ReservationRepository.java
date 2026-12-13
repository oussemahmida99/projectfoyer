package tn.esprit.gestionfoyer.repository;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;
import org.springframework.stereotype.Repository;
import tn.esprit.gestionfoyer.entity.Reservation;

import java.time.LocalDate;
import java.util.List;

@Repository
public interface ReservationRepository extends JpaRepository<Reservation, String> {
    List<Reservation> findByEstValide(Boolean estValide);
    List<Reservation> findByAnneeUniversitaire(LocalDate anneeUniversitaire);

    @Query("SELECT DISTINCT r FROM Universite u " +
           "JOIN u.foyer f " +
           "JOIN f.blocs b " +
           "JOIN b.chambres c " +
           "JOIN c.reservations r " +
           "WHERE u.nomUniversite = :nomUniversite " +
           "AND YEAR(r.anneeUniversitaire) = :annee")
    List<Reservation> findByAnneeUniversitaireAndNomUniversite(
            @Param("annee") int annee,
            @Param("nomUniversite") String nomUniversite);
}
