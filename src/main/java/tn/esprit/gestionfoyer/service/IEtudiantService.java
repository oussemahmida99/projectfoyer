
package tn.esprit.gestionfoyer.service;

import tn.esprit.gestionfoyer.DTO.EtudiantRequestDto;
import tn.esprit.gestionfoyer.DTO.EtudiantResponseDto;

import java.util.List;

public interface IEtudiantService {

    List<EtudiantResponseDto> retrieveAllEtudiants();

    List<EtudiantResponseDto> addEtudiants(
            List<EtudiantRequestDto> etudiants);

    EtudiantResponseDto addEtudiant(EtudiantRequestDto e);

    EtudiantResponseDto updateEtudiant(
            Long idEtudiant,
            EtudiantRequestDto e);

    EtudiantResponseDto retrieveEtudiant(Long idEtudiant);

    void removeEtudiant(Long idEtudiant);
}
