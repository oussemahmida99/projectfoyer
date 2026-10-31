package tn.esprit.gestionfoyer.entity;

import jakarta.persistence.*;
import lombok.*;

import java.io.Serializable;
import java.time.LocalDate;
import java.util.ArrayList;
import java.util.List;

@Entity
@Getter
@Setter
@NoArgsConstructor
@AllArgsConstructor
@Builder
@ToString(exclude = "etudiants")
public class Reservation implements Serializable {

    @Id
    private String idReservation;

    private LocalDate anneeUniversitaire;

    private Boolean estValide;

    @ManyToMany(cascade = CascadeType.ALL)
    @JoinTable(
            name = "reservation_etudiant",
            joinColumns = @JoinColumn(name = "reservation_id"),
            inverseJoinColumns = @JoinColumn(name = "etudiant_id")
    )
    @Builder.Default
    private List<Etudiant> etudiants = new ArrayList<>();
}
