package tn.esprit.gestionfoyer.service;

import tn.esprit.gestionfoyer.entity.Chambre;
import tn.esprit.gestionfoyer.entity.TypeChambre;

import java.util.List;

public interface IChambreService {
    List<Chambre> retrieveAllChambres();

    Chambre addChambre(Chambre c);

    Chambre updateChambre(Chambre c);

    Chambre retrieveChambre(Long idChambre);

    void removeChambre(Long idChambre);

    List<Chambre> getChambresParNomBloc(String nomBloc);

    List<Chambre> getChambresParType(TypeChambre type);

    List<Chambre> getChambresNonReserveParNomUniversiteEtTypeChambre(String nomUniversite, TypeChambre type);
}
