package tn.esprit.gestionfoyer.service;

import tn.esprit.gestionfoyer.entity.Bloc;
import java.util.List;

public interface IBlocService {
    List<Bloc> retrieveBlocs();
    Bloc updateBloc(Bloc bloc);
    Bloc addBloc(Bloc bloc);
    Bloc retrieveBloc(Long idBloc);
    void removeBloc(Long idBloc);
    Bloc affecterChambresABloc(List<Long> numChambre, String nomBloc);
}
