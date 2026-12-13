
package tn.esprit.gestionfoyer.service;

import lombok.RequiredArgsConstructor;
import org.springframework.stereotype.Service;

import tn.esprit.gestionfoyer.DTO.EtudiantRequestDto;
import tn.esprit.gestionfoyer.DTO.EtudiantResponseDto;
import tn.esprit.gestionfoyer.Mapper.EtudiantMapper;
import tn.esprit.gestionfoyer.entity.Etudiant;
import tn.esprit.gestionfoyer.repository.EtudiantRepository;

import java.util.List;

@Service
@RequiredArgsConstructor
@SuppressWarnings("null")
public class EtudiantServiceImpl implements IEtudiantService {

    private final EtudiantRepository etudiantRepository;
    private final EtudiantMapper etudiantMapper;

    // Retrieve all students
    @Override
    public List<EtudiantResponseDto> retrieveAllEtudiants() {
        return etudiantRepository.findAll()
                .stream()
                .map(etudiantMapper::toResponseDto)
                .toList();
    }

    // Add multiple students
    @Override
    public List<EtudiantResponseDto> addEtudiants(
            List<EtudiantRequestDto> etudiants) {

        List<Etudiant> entities = etudiants.stream()
                .map(etudiantMapper::toEntity)
                .toList();

        return etudiantRepository.saveAll(entities)
                .stream()
                .map(etudiantMapper::toResponseDto)
                .toList();
    }

    // Add one student
    @Override
    public EtudiantResponseDto addEtudiant(EtudiantRequestDto e) {

        Etudiant etudiant = etudiantMapper.toEntity(e);

        Etudiant savedEtudiant = etudiantRepository.save(etudiant);

        return etudiantMapper.toResponseDto(savedEtudiant);
    }

    // Update student
    @Override
    public EtudiantResponseDto updateEtudiant(
            Long idEtudiant,
            EtudiantRequestDto e) {

        Etudiant existingEtudiant = etudiantRepository
                .findById(idEtudiant)
                .orElseThrow(() -> new RuntimeException("Etudiant not found with ID: " + idEtudiant));

        Etudiant updatedEtudiant = etudiantMapper.toEntity(e);

        updatedEtudiant.setIdEtudiant(existingEtudiant.getIdEtudiant());
        updatedEtudiant.setReservations(existingEtudiant.getReservations());

        Etudiant savedEtudiant = etudiantRepository.save(updatedEtudiant);

        return etudiantMapper.toResponseDto(savedEtudiant);
    }

    // Retrieve one student
    @Override
    public EtudiantResponseDto retrieveEtudiant(Long idEtudiant) {

        Etudiant etudiant = etudiantRepository.findById(idEtudiant)
                .orElseThrow(() -> new RuntimeException("Etudiant not found with ID: " + idEtudiant));

        return etudiantMapper.toResponseDto(etudiant);
    }

    // Delete student
    @Override
    public void removeEtudiant(Long idEtudiant) {

        if (!etudiantRepository.existsById(idEtudiant)) {
            throw new RuntimeException("Etudiant not found with ID: " + idEtudiant);
        }

        etudiantRepository.deleteById(idEtudiant);
    }
}
