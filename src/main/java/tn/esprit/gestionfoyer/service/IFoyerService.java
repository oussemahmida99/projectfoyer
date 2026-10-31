package tn.esprit.gestionfoyer.service;

import tn.esprit.gestionfoyer.entity.Foyer;
import java.util.List;

public interface IFoyerService {
    List<Foyer> retrieveAllFoyers();
    Foyer addFoyer(Foyer f);
    Foyer updateFoyer(Foyer f);
    Foyer retrieveFoyer(Long idFoyer);
    void removeFoyer(Long idFoyer);
    Foyer ajouterFoyerEtAffecterAUniversite(Foyer foyer, Long idUniversite);
}
