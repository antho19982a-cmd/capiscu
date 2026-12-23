// Les infos qui changent. C'est le seul fichier à modifier au quotidien.
const INFOS={
// Bandeau rouge. null = rien. Exemple : {titre:"Accident sur la RT 20 à Mezzavia",texte:"Gros bouchons vers Ajaccio. Signalé à 17 h 42.",fin:"2026-12-23T20:00"}
// Il disparaît tout seul après l'heure de fin.
alerte:null,
// Vigilance de Météo-France. Couleurs : "vert", "jaune", "orange", "rouge".
// Elle disparaît 10 heures après l'émission, la vignette officielle reste affichée.
vigilance:{emise:"2026-12-23T06:01",fin:"2026-12-24T00:00",hauteCorse:"jaune",corseDuSud:"jaune",titre:"Jaune pour les avalanches",texte:"Toute la Corse est concernée jusqu’à minuit. Retour au vert demain."},
// État des cols. Il disparaît tout seul 6 heures après le relevé.
// etat : "obligatoire", "glissant", "ferme", "ouvert"
routes:{releve:null,lignes:[]}
// Les brèves sont dans breves.json.
};
