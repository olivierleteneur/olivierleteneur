"""Words shown on the profile, in French and English. Edit here, then rebuild."""

LINKEDIN = "https://www.linkedin.com/in/olivier-leteneur"
GITHUB = "https://github.com/olivierleteneur"

REFERENCES = ("Nissan · Renault · Axa · Société Générale · SNCF Connect · Pôle Emploi · "
              "Institut Français du Pétrole · EDF…")

PROJECTS = (
    ("git-toolbox", f"{GITHUB}/infra-python-gitToolbox", {
        "fr": ("git-toolbox", "Entretenir un dossier de dépôts git sans rien casser. 121 tests."),
        "en": ("git-toolbox", "Keep a folder of git repositories tidy without breaking anything. 121 tests."),
    }),
    ("hydration", f"{GITHUB}/products-application-hydratation", {
        "fr": ("Hydratation", "Suivre l'eau bue dans la journée, sans aucune dépendance."),
        "en": ("Hydration tracker", "Daily water intake tracking, with no dependency."),
    }),
    ("compliments", f"{GITHUB}/products-module-MMM-Compliments_ResponsibleDigital", {
        "fr": ("Compliments responsables", "Des conseils de sobriété numérique pour MagicMirror²."),
        "en": ("Responsible compliments", "Digital sobriety tips for MagicMirror²."),
    }),
    ("templates", f"{GITHUB}?tab=repositories&q=infra-template", {
        "fr": ("Modèles de fichiers", "Des points de départ propres pour neuf langages."),
        "en": ("File templates", "Clean starting points for nine languages."),
    }),
)

TEXT = {
    "fr": {
        "bento_lead": "Directeur technique. Je relie les métiers pour livrer.",
        "bento_sub": "Projets, équipes, cloud, développement et IA, avec le sens de l'organisation.",
        "method_title": "J'organise",
        "steps": (
            ("Cadrer", "Le besoin, les contraintes, le critère de réussite"),
            ("Organiser", "L'équipe, le calendrier, les ressources"),
            ("Livrer", "En production, malgré les contraintes"),
            ("Transmettre", "Documenter pour que cela dure"),
        ),
        "stats": (("1996", "début dans l'informatique"), ("5 à 15", "personnes pilotées")),
        "disciplines_title": "Pluridisciplinaire",
        "disciplines": (
            ("Pilotage de projets", "Mener l'équipe et arbitrer", "Agile, équipes de 5 à 15, budgets"),
            ("Cloud et DevOps", "Concevoir, migrer, maîtriser les coûts", "AWS, GCP, Terraform, Docker, CI/CD"),
            ("IA et data", "Transformer un besoin en outil utile", "LLM, chatbots, RAG local, Python"),
            ("Développement", "Prototyper puis industrialiser", "JavaScript, Node, PHP"),
            ("Exploitation", "Faire tourner dans la durée", "ITIL, supervision, automatisation"),
            ("Numérique responsable", "Faire plus sobre", "Green IT, éco-conception"),
        ),
        "lines": (
            ("Pilotage", ("Agile", "Équipes de 5 à 15", "Budgets")),
            ("Cloud et DevOps", ("AWS", "Terraform", "CI/CD")),
            ("IA et data", ("Python", "Chatbots", "RAG local")),
            ("Développement", ("JavaScript", "Node", "PHP")),
            ("Exploitation", ("ITIL", "Supervision", "Automatisation")),
            ("Numérique responsable", ("Green IT", "Éco-conception", "Sobriété")),
        ),
        "hub": ("Direction", "de projet"),
        "terminus": ("Projet", "livré"),
        "metro_title": "Multipotentialiste, avec un plan.",
        "metro_sub": ("Olivier Leteneur, directeur technique. Cinq lignes de métier, un même terminus : "
                      "des projets livrés. Dans l'informatique depuis 1996."),
        "direct_title": "La ligne directe : comment je mène un projet",
        "edito_title": ("Je mets de ", "l'ordre", " dans la complexité."),
        "edito_sub": ("Olivier Leteneur, directeur technique pluridisciplinaire. Je pilote des projets et des "
                      "équipes, en gardant les mains dans le cloud, le code et l'IA. Depuis 1996."),
        "method_section": "Ma façon de mener un projet",
        "disciplines_section": "Six disciplines, une seule personne",
        "projects_section": "Quelques projets à voir",
        "columns": ("Discipline", "Ce que j'y fais", "Outils"),
        "project_columns": ("Projet", "En bref"),
        "step_columns": ("Étape", "Ce que je fais"),
        "see_repo": "Voir le dépôt →",
        "contact": "Me contacter sur LinkedIn →",
        "references": "Quelques références",
    },
    "en": {
        "bento_lead": "Technical Director. I connect disciplines to ship.",
        "bento_sub": "Projects, teams, cloud, development and AI, with a feel for organisation.",
        "method_title": "How I organise",
        "steps": (
            ("Frame", "The need, the constraints, what success means"),
            ("Organise", "The team, the schedule, the resources"),
            ("Deliver", "In production, whatever the constraints"),
            ("Hand over", "Documented so that it lasts"),
        ),
        "stats": (("1996", "started in IT"), ("5–15", "people led")),
        "disciplines_title": "Multidisciplinary",
        "disciplines": (
            ("Project leadership", "Lead the team and arbitrate", "Agile, teams of 5 to 15, budgets"),
            ("Cloud and DevOps", "Design, migrate, control costs", "AWS, GCP, Terraform, Docker, CI/CD"),
            ("AI and data", "Turn a need into a useful tool", "LLM, chatbots, local RAG, Python"),
            ("Development", "Prototype, then industrialise", "JavaScript, Node, PHP"),
            ("Operations", "Keep it running over time", "ITIL, monitoring, automation"),
            ("Responsible digital", "Do more with less", "Green IT, eco-design"),
        ),
        "lines": (
            ("Management", ("Agile", "Teams of 5 to 15", "Budgets")),
            ("Cloud and DevOps", ("AWS", "Terraform", "CI/CD")),
            ("AI and data", ("Python", "Chatbots", "Local RAG")),
            ("Development", ("JavaScript", "Node", "PHP")),
            ("Operations", ("ITIL", "Monitoring", "Automation")),
            ("Responsible digital", ("Green IT", "Eco-design", "Sobriety")),
        ),
        "hub": ("Project", "leadership"),
        "terminus": ("Project", "shipped"),
        "metro_title": "Multipotentialite, with a plan.",
        "metro_sub": ("Olivier Leteneur, Technical Director. Five lines of work, one terminus: shipped "
                      "projects. In IT since 1996."),
        "direct_title": "The direct line: how I run a project",
        "edito_title": ("I bring ", "order", " to complexity."),
        "edito_sub": ("Olivier Leteneur, multidisciplinary Technical Director. I lead projects and teams while "
                      "staying hands-on with cloud, code and AI. Since 1996."),
        "method_section": "How I run a project",
        "disciplines_section": "Six disciplines, one person",
        "projects_section": "A few projects to look at",
        "columns": ("Discipline", "What I do", "Tools"),
        "project_columns": ("Project", "In short"),
        "step_columns": ("Step", "What I do"),
        "see_repo": "See the repository →",
        "contact": "Get in touch on LinkedIn →",
        "references": "A few references",
    },
}
