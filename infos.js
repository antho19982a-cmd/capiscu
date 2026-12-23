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
routes:{releve:null,lignes:[]},
// Une brève dont l'heure n'est pas encore passée reste cachée. "fin" est facultatif : la brève disparaît à cette heure.
breves:[
{date:"2026-12-23T20:00",titre:"À Bastia, la musique en plein air s’arrêtera à 18 h 30 le 24 décembre",texte:"Des riverains voulaient faire suspendre ces animations du réveillon dans le centre ancien, le tribunal a refusé.",source:"Corse Net Infos"},
{date:"2026-12-23T15:00",fin:"2026-12-24T00:00",titre:"Dernier jour pour le marché de Noël de Bastia",texte:"Le groupe I Pignotti est en concert à 21 h place Saint-Nicolas.",source:"Isula.corsica"},
{date:"2026-12-23T12:00",titre:"Ajaccio ne doit pas devenir une ville « impersonnelle », dit son premier adjoint",texte:"Alexandre Farina demande plus de vigilance sur les permis de construire.",source:"Corse Net Infos"},
{date:"2026-12-23T08:45",fin:"2026-12-25T00:00",titre:"Les trains périurbains sont gratuits les 23 et 24 décembre",texte:"La gratuité concerne les trajets entre Bastia et Casamozza et entre Ajaccio et Mezzana. L’opération est menée avec les villes de Bastia et d’Ajaccio.",source:"Chemins de fer de la Corse"},
{date:"2026-12-22T19:57",titre:"Près de 600 000 € d’irrégularités sur le salaire d’une ancienne directrice",texte:"La Chambre régionale des comptes vise le centre de gestion de Corse-du-Sud, sur 5 ans. L’ancienne directrice conteste ce montant.",source:"RCFM"},
{date:"2026-12-22T19:52",titre:"Vueling relance ses vols directs entre Bastia et Barcelone",texte:"Il y aura 2 vols par semaine, le mercredi et le samedi, du 16 juin au 11 septembre 2027.",source:"Corse-Matin"}
]};
