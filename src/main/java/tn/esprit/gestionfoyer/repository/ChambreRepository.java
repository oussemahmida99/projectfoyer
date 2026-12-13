package tn.esprit.gestionfoyer.repository;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;
import org.springframework.stereotype.Repository;
import tn.esprit.gestionfoyer.entity.Chambre;
import tn.esprit.gestionfoyer.entity.TypeChambre;

import java.util.Collection;
import java.util.List;
import java.util.Optional;

@Repository
public interface ChambreRepository extends JpaRepository<Chambre, Long> {
    Optional<Chambre> findByNumeroChambre(Long numeroChambre);

    Optional<Chambre> findFirstByNumeroChambre(Long numeroChambre);

    List<Chambre> findByTypeC(TypeChambre typeC);

    List<Chambre> findByBlocIdBloc(Long idBloc);

    List<Chambre> findAllByNumeroChambreIn(Collection<Long> numeros);

    @Query("SELECT c FROM Chambre c WHERE c.bloc.nomBloc = :nomBloc")
    List<Chambre> findByNomBloc(@Param("nomBloc") String nomBloc);

    @Query("SELECT c FROM Chambre c JOIN c.reservations r WHERE r.idReservation = :idRes")
    Optional<Chambre> findByReservationId(@Param("idRes") String idRes);

    @Query("SELECT c FROM Chambre c " +
           "WHERE c.bloc.foyer.universite.nomUniversite = :nomUniversite " +
           "AND c.typeC = :type " +
           "AND c NOT IN (" +
           "    SELECT ch FROM Chambre ch JOIN ch.reservations r " +
           "    WHERE r.estValide = true AND YEAR(r.anneeUniversitaire) = :annee" +
           ")")
    List<Chambre> findChambresNonReserveesParNomUniversiteEtType(
            @Param("nomUniversite") String nomUniversite,
            @Param("type") TypeChambre type,
            @Param("annee") int annee);
}
