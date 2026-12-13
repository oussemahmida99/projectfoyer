
package tn.esprit.gestionfoyer.DTO;

import lombok.*;

import java.time.LocalDate;

@Getter
@Setter
@NoArgsConstructor
@AllArgsConstructor
@Builder
public class EtudiantRequestDto {

    private String nomEt;

    private String prenomEt;

    private Long cin;

    private String ecole;

    private LocalDate dateNaissance;
}
