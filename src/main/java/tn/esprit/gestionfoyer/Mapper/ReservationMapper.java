package tn.esprit.gestionfoyer.Mapper;

import org.mapstruct.Mapper;
import org.mapstruct.Mapping;
import org.mapstruct.Named;
import tn.esprit.gestionfoyer.DTO.ReservationResponseDto;
import tn.esprit.gestionfoyer.entity.Chambre;
import tn.esprit.gestionfoyer.entity.Etudiant;
import tn.esprit.gestionfoyer.entity.Reservation;

import java.util.Collections;
import java.util.List;

@Mapper(componentModel = "spring")
public interface ReservationMapper {

    @Mapping(target = "idReservation", source = "reservation.idReservation")
    @Mapping(target = "anneeUniversitaire", source = "reservation.anneeUniversitaire")
    @Mapping(target = "estValide", source = "reservation.estValide")
    @Mapping(target = "numeroChambre", source = "chambre.numeroChambre")
    @Mapping(target = "typeC", source = "chambre.typeC")
    @Mapping(target = "nomBloc", source = "chambre.bloc.nomBloc")
    @Mapping(target = "etudiants", source = "reservation.etudiants", qualifiedByName = "mapEtudiantsToNames")
    ReservationResponseDto toResponseDto(Reservation reservation, Chambre chambre);

    @Named("mapEtudiantsToNames")
    default List<String> mapEtudiantsToNames(List<Etudiant> etudiants) {
        if (etudiants == null || etudiants.isEmpty()) {
            return Collections.emptyList();
        }
        return etudiants.stream()
                .map(e -> (e.getNomEt() != null ? e.getNomEt() : "") + " " + (e.getPrenomEt() != null ? e.getPrenomEt() : ""))
                .map(String::trim)
                .toList();
    }
}
