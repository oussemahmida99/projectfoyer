package tn.esprit.gestionfoyer.repository;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;
import tn.esprit.gestionfoyer.entity.Etudiant;

import java.util.Optional;

@Repository
public interface EtudiantRepository extends JpaRepository<Etudiant, Long> {
    Optional<Etudiant> findByCin(Long cin);
    Optional<Etudiant> findFirstByCin(Long cin);
    Optional<Etudiant> findByNomEtAndPrenomEt(String nomEt, String prenomEt);
}
