package tn.esprit.gestionfoyer.repository;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;
import tn.esprit.gestionfoyer.entity.Bloc;

import java.util.List;
import java.util.Optional;

@Repository
public interface BlocRepository extends JpaRepository<Bloc, Long> {
    Optional<Bloc> findByNomBloc(String nomBloc);
    Optional<Bloc> findFirstByNomBloc(String nomBloc);
    List<Bloc> findByFoyerIdFoyer(Long idFoyer);
}
