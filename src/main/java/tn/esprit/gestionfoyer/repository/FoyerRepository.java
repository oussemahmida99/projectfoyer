package tn.esprit.gestionfoyer.repository;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;
import tn.esprit.gestionfoyer.entity.Foyer;

import java.util.Optional;

@Repository
public interface FoyerRepository extends JpaRepository<Foyer, Long> {
    Optional<Foyer> findByNomFoyer(String nomFoyer);
    Optional<Foyer> findFirstByNomFoyer(String nomFoyer);
}
