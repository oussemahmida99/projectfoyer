package tn.esprit.gestionfoyer.DTO;

import lombok.*;
import tn.esprit.gestionfoyer.entity.TypeChambre;

import java.time.LocalDate;
import java.util.List;

@Getter
@Setter
@NoArgsConstructor
@AllArgsConstructor
@Builder
public class ReservationResponseDto {

    private String idReservation;

    private LocalDate anneeUniversitaire;

    private Boolean estValide;

    private Long numeroChambre;

    private TypeChambre typeC;

    private String nomBloc;

    private List<String> etudiants;
}
