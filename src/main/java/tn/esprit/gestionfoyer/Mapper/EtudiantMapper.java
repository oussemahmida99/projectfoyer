
package tn.esprit.gestionfoyer.Mapper;

import org.mapstruct.Mapper;
import org.mapstruct.Mapping;

import tn.esprit.gestionfoyer.DTO.EtudiantRequestDto;
import tn.esprit.gestionfoyer.DTO.EtudiantResponseDto;
import tn.esprit.gestionfoyer.entity.Etudiant;

@Mapper(componentModel = "spring")
public interface EtudiantMapper {

    // Request DTO -> Entity
    @Mapping(target = "idEtudiant", ignore = true)
    @Mapping(target = "reservations", ignore = true)
    Etudiant toEntity(EtudiantRequestDto dto);

    // Entity -> Response DTO
    EtudiantResponseDto toResponseDto(Etudiant etudiant);
}
