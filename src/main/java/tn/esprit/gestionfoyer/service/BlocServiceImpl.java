package tn.esprit.gestionfoyer.service;

import lombok.RequiredArgsConstructor;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import tn.esprit.gestionfoyer.entity.Bloc;
import tn.esprit.gestionfoyer.entity.Chambre;
import tn.esprit.gestionfoyer.repository.BlocRepository;
import tn.esprit.gestionfoyer.repository.ChambreRepository;

import java.util.HashSet;
import java.util.List;
import java.util.Set;

@Service
@RequiredArgsConstructor
@SuppressWarnings("null")
public class BlocServiceImpl implements IBlocService {

    private final BlocRepository blocRepository;
    private final ChambreRepository chambreRepository;

    @Override
    public List<Bloc> retrieveBlocs() {
        return blocRepository.findAll();
    }

    @Override
    public Bloc updateBloc(Bloc bloc) {
        return blocRepository.save(bloc);
    }

    @Override
    public Bloc addBloc(Bloc bloc) {
        return blocRepository.save(bloc);
    }

    @Override
    public Bloc retrieveBloc(Long idBloc) {
        return blocRepository.findById(idBloc).orElse(null);
    }

    @Override
    public void removeBloc(Long idBloc) {
        blocRepository.deleteById(idBloc);
    }

    @Override
    @Transactional
    public Bloc affecterChambresABloc(List<Long> numChambre, String nomBloc) {
        Bloc bloc = blocRepository.findByNomBloc(nomBloc).orElse(null);
        if (bloc != null && numChambre != null && !numChambre.isEmpty()) {
            // 1. Remove duplicate numbers using HashSet
            Set<Long> uniqueNums = new HashSet<>(numChambre);

            // 2. Single batch SELECT query with IN clause
            List<Chambre> chambres = chambreRepository.findAllByNumeroChambreIn(uniqueNums);

            // 3. Assign bloc to each chambre
            for (Chambre chambre : chambres) {
                chambre.setBloc(bloc);
            }

            // 4. Batch save (or rely on Hibernate dirty checking via @Transactional)
            chambreRepository.saveAll(chambres);
        }
        return bloc;
    }
}
