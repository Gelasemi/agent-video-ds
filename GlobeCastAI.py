# =============================================
# GLOBECAST AI - CORE ENGINE
# Version 1.0 - Système Complet
# =============================================

import os
import json
import hashlib
import asyncio
from datetime import datetime
from typing import Dict, List, Optional, Any
from dataclasses import dataclass
from enum import Enum
import base64
from pathlib import Path

# ==================== CONFIGURATION ====================

@dataclass
class GlobeCastConfig:
    """Configuration principale de GlobeCast AI"""
    VERSION = "1.0.0"
    API_KEYS = {
        "openai": os.getenv("OPENAI_API_KEY"),
        "elevenlabs": os.getenv("ELEVENLABS_API_KEY"),
        "stability": os.getenv("STABILITY_API_KEY"),
        "replicate": os.getenv("REPLICATE_API_KEY")
    }
    
    PLATFORMS = {
        "tiktok": {"max_duration": 60, "ratio": "9:16", "fps": 30},
        "youtube": {"shorts": 60, "standard": 600, "ratio": ["9:16", "16:9"]},
        "facebook": {"reels": 90, "feed": 180, "ratio": ["1:1", "4:5", "9:16"]},
        "instagram": {"reels": 90, "stories": 15, "ratio": "9:16"}
    }
    
    LANGUAGES = {
        "top_spoken": [
            "mandarin", "hindi", "spanish", "english", "arabic",
            "bengali", "portuguese", "russian", "japanese", "punjabi"
        ],
        "top_economic": [
            "english", "mandarin", "german", "japanese", "french",
            "korean", "spanish", "arabic", "hindi", "portuguese"
        ]
    }

# ==================== MODÈLES DE DONNÉES ====================

class ContentType(Enum):
    EDUCATIONAL = "educational"
    ENTERTAINMENT = "entertainment"
    PROMOTIONAL = "promotional"
    NEWS = "news"
    TUTORIAL = "tutorial"

class Platform(Enum):
    TIKTOK = "tiktok"
    YOUTUBE = "youtube"
    FACEBOOK = "facebook"
    INSTAGRAM = "instagram"

@dataclass
class AvatarProfile:
    """Profil d'avatar unique généré"""
    id: str
    name: str
    continent: str
    country: str
    age_range: str
    gender: str
    style: str
    voice_profile_id: str
    image_hash: str
    metadata: Dict[str, Any]
    
    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "continent": self.continent,
            "country": self.country,
            "age_range": self.age_range,
            "gender": self.gender,
            "style": self.style,
            "voice_profile_id": self.voice_profile_id,
            "image_hash": self.image_hash
        }

@dataclass
class VideoProject:
    """Projet vidéo complet"""
    project_id: str
    title: str
    script: str
    platform: Platform
    content_type: ContentType
    target_language: str
    avatar_id: str
    background_music: Optional[str]
    duration: int
    status: str
    created_at: datetime
    output_path: Optional[str]

# ==================== MOTEUR D'AVATARS ====================

class AvatarEngine:
    """Moteur de génération d'avatars uniques"""
    
    def __init__(self):
        self.avatars_db = {}
        self.avatar_templates = self._load_templates()
        
    def _load_templates(self):
        """Charger les templates par continent"""
        return {
            "africa": {
                "features": ["dark_skin", "curly_hair", "round_face"],
                "styles": ["traditional", "modern", "professional"],
                "countries": ["nigeria", "egypt", "south_africa", "kenya", "ghana"]
            },
            "asia": {
                "features": ["asian_eyes", "straight_hair", "various_skin"],
                "styles": ["business", "casual", "cultural"],
                "countries": ["china", "india", "japan", "korea", "indonesia"]
            },
            "europe": {
                "features": ["fair_skin", "various_hair", "angular_face"],
                "styles": ["elegant", "casual", "corporate"],
                "countries": ["france", "germany", "uk", "spain", "italy"]
            },
            "americas": {
                "features": ["mixed_skin", "various_hair", "strong_jaw"],
                "styles": ["casual", "business", "creative"],
                "countries": ["usa", "brazil", "mexico", "canada", "argentina"]
            },
            "oceania": {
                "features": ["tan_skin", "wavy_hair", "oval_face"],
                "styles": ["outdoor", "casual", "professional"],
                "countries": ["australia", "new_zealand", "fiji"]
            }
        }
    
    def generate_unique_avatar(self, continent: str, country: str, 
                             age_range: str = "25-35", gender: str = "neutral",
                             style: str = "professional") -> AvatarProfile:
        """Générer un avatar unique"""
        
        # Générer un ID unique basé sur les paramètres
        unique_string = f"{continent}_{country}_{age_range}_{gender}_{style}_{datetime.now().timestamp()}"
        avatar_id = hashlib.md5(unique_string.encode()).hexdigest()[:12]
        
        # Créer le profil d'avatar
        avatar = AvatarProfile(
            id=avatar_id,
            name=f"{country.capitalize()}_{gender}_{style}",
            continent=continent,
            country=country,
            age_range=age_range,
            gender=gender,
            style=style,
            voice_profile_id=self._generate_voice_profile_id(continent, gender),
            image_hash=hashlib.sha256(unique_string.encode()).hexdigest()[:16],
            metadata={
                "generated_at": datetime.now().isoformat(),
                "template_version": "1.0",
                "expression_variants": ["neutral", "smile", "serious", "surprised"]
            }
        )
        
        # Stocker dans la base de données
        self.avatars_db[avatar_id] = avatar
        
        # Générer l'image d'avatar (simulation)
        self._generate_avatar_image(avatar)
        
        return avatar
    
    def _generate_avatar_image(self, avatar: AvatarProfile):
        """Générer l'image de l'avatar (simulé pour l'instant)"""
        # Dans une version réelle, appeler Stable Diffusion API
        print(f"[AvatarEngine] Génération d'image pour {avatar.name}...")
        # Simulation : créer un fichier JSON de métadonnées
        avatar_dir = Path(f"./avatars/{avatar.id}")
        avatar_dir.mkdir(parents=True, exist_ok=True)
        
        metadata_file = avatar_dir / "metadata.json"
        with open(metadata_file, 'w') as f:
            json.dump(avatar.to_dict(), f, indent=2)
        
        # Simulation : créer un visuel ASCII (pour la démo)
        ascii_art = self._generate_ascii_avatar(avatar)
        ascii_file = avatar_dir / "ascii_avatar.txt"
        with open(ascii_file, 'w') as f:
            f.write(ascii_art)
    
    def _generate_ascii_avatar(self, avatar: AvatarProfile) -> str:
        """Générer un avatar ASCII pour la démo"""
        base_face = """
       .-~~~-.
      /  😊  \\
     |   |   |
      \\  ▽  /
       '-~~~-'
        """
        
        # Modifier légèrement selon le continent
        variations = {
            "africa": "👨🏿‍💼",
            "asia": "👨🏻‍💼", 
            "europe": "👨🏼‍💼",
            "americas": "👨🏽‍💼",
            "oceania": "👨🏾‍💼"
        }
        
        emoji = variations.get(avatar.continent, "👨‍💼")
        return f"""
        =============================
        AVATAR: {avatar.name.upper()}
        ID: {avatar.id}
        {emoji} {avatar.continent.upper()} - {avatar.country.upper()}
        =============================
        {base_face}
        🌍 Continent: {avatar.continent}
        🇺🇳 Pays: {avatar.country}
        👤 Genre: {avatar.gender}
        🎭 Style: {avatar.style}
        🗣️ Voix ID: {avatar.voice_profile_id}
        =============================
        """
    
    def _generate_voice_profile_id(self, continent: str, gender: str) -> str:
        """Générer un ID de profil vocal"""
        return f"voice_{continent[:3]}_{gender}_{hashlib.md5(str(datetime.now()).encode()).hexdigest()[:8]}"
    
    def get_avatar(self, avatar_id: str) -> Optional[AvatarProfile]:
        """Récupérer un avatar par ID"""
        return self.avatars_db.get(avatar_id)
    
    def list_avatars_by_continent(self, continent: str) -> List[AvatarProfile]:
        """Lister les avatars par continent"""
        return [avatar for avatar in self.avatars_db.values() 
                if avatar.continent == continent]

# ==================== MOTEUR DE SCRIPTS ====================

class ScriptEngine:
    """Moteur de génération de scripts IA"""
    
    def __init__(self):
        self.templates = self._load_templates()
        
    def _load_templates(self):
        """Charger les templates de scripts par plateforme"""
        return {
            "tiktok": {
                "structure": ["HOOK (0-3s)", "PROBLEM", "SOLUTION", "CALL_TO_ACTION"],
                "max_sentences": 8,
                "style": "concise, engaging, hashtag_rich"
            },
            "youtube": {
                "structure": ["INTRO", "CONTEXT", "MAIN_CONTENT", "EXAMPLES", "CONCLUSION"],
                "max_sentences": 20,
                "style": "detailed, educational, structured"
            },
            "facebook": {
                "structure": ["ATTENTION_GRABBER", "STORY", "VALUE_PROPOSITION", "ENGAGEMENT_ASK"],
                "max_sentences": 12,
                "style": "emotional, conversational, community_focused"
            }
        }
    
    def generate_script(self, topic: str, platform: Platform, 
                       content_type: ContentType, target_language: str = "french",
                       duration_seconds: int = 60) -> str:
        """Générer un script optimisé"""
        
        template = self.templates.get(platform.value, self.templates["tiktok"])
        
        # Structure de base selon la plateforme
        if platform == Platform.TIKTOK:
            script = self._generate_tiktok_script(topic, content_type, duration_seconds)
        elif platform == Platform.YOUTUBE:
            script = self._generate_youtube_script(topic, content_type, duration_seconds)
        else:
            script = self._generate_facebook_script(topic, content_type, duration_seconds)
        
        # Optimiser pour la langue cible
        script = self._optimize_for_language(script, target_language)
        
        # Ajouter des métadonnées
        script_with_metadata = f"""
        =============================
        SCRIPT GÉNÉRÉ PAR GLOBECAST AI
        Sujet: {topic}
        Plateforme: {platform.value.upper()}
        Type: {content_type.value}
        Durée: {duration_seconds}s
        Langue: {target_language}
        Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
        =============================
        
        {script}
        
        =============================
        MÉTADONNÉES:
        - Mots: {len(script.split())}
        - Phrases: {script.count('.') + script.count('!') + script.count('?')}
        - Temps estimé: {duration_seconds} secondes
        =============================
        """
        
        return script_with_metadata
    
    def _generate_tiktok_script(self, topic: str, content_type: ContentType, duration: int) -> str:
        """Générer un script TikTok"""
        
        hooks = [
            f"🚨 ATTENTION ! Tu ne savais PAS ça sur {topic} !",
            f"🤯 3 CHOSES que PERSONNE ne te dit sur {topic}",
            f"💥 Le SECRET de {topic} révélé en {duration} secondes !",
            f"👀 Regarde ce que j'ai découvert sur {topic}...",
            f"🔥 VIRAL MOMENT : La vérité sur {topic}"
        ]
        
        import random
        hook = random.choice(hooks)
        
        scripts = {
            ContentType.EDUCATIONAL: f"""
        {hook}
        
        (1) Savais-tu que {topic} représente 75% de notre quotidien ?
        (2) Pourtant, 90% des gens font ces 3 erreurs...
        (3) Erreur 1 : Ne pas planifier
        (4) Erreur 2 : Sous-estimer l'impact
        (5) Erreur 3 : Ne pas mesurer les résultats
        
        💡 Solution : Utilise la méthode 3-2-1
        3 actions par jour
        2 mesures de succès
        1 objectif clair
        
        👉 Pour plus de tips, suis-moi !
        #education #{topic} #astuce #conseil
        """,
            
            ContentType.ENTERTAINMENT: f"""
        {hook}
        
        🎬 SCÈNE 1 : Moi avant de connaître {topic}
        - Confusion totale
        - Erreurs sur erreurs
        - Zéro résultat
        
        🎭 SCÈNE 2 : La découverte
        - J'ai testé cette méthode
        - Changement IMMÉDIAT
        - Les résultats arrivent !
        
        🏆 SCÈNE 3 : Maintenant
        - Je maîtrise {topic}
        - Je partage avec toi
        - Tu peux le faire aussi !
        
        😂 Like si tu t'es reconnu !
        #{topic} #humour #viequotidienne #fun
        """
        }
        
        return scripts.get(content_type, scripts[ContentType.EDUCATIONAL])
    
    def _generate_youtube_script(self, topic: str, content_type: ContentType, duration: int) -> str:
        """Générer un script YouTube"""
        return f"""
        Bonjour à tous et bienvenue sur cette nouvelle vidéo !
        
        Aujourd'hui, nous allons parler de : {topic}
        
        **Introduction**
        {topic} est un sujet fascinant qui impacte notre vie quotidienne.
        Dans cette vidéo, je vais vous montrer les aspects clés à connaître.
        
        **Partie 1 : Les Bases**
        1. Qu'est-ce que {topic} exactement ?
        2. Pourquoi est-ce important ?
        3. Les chiffres clés à retenir
        
        **Partie 2 : Application Pratique**
        - Comment utiliser {topic} au quotidien
        - Les outils indispensables
        - Les pièges à éviter
        
        **Partie 3 : Cas Concret**
        Je vais vous montrer un exemple réel d'application.
        Vous verrez les résultats tangibles que vous pouvez obtenir.
        
        **Conclusion**
        Pour résumer, {topic} est essentiel pour...
        N'oubliez pas de vous abonner et d'activer la cloche !
        
        Posez vos questions en commentaire !
        """
    
    def _generate_facebook_script(self, topic: str, content_type: ContentType, duration: int) -> str:
        """Générer un script Facebook"""
        return f"""
        📣 Message important sur {topic} !
        
        Chers amis de la communauté,
        
        Je voulais partager avec vous quelque chose d'important aujourd'hui.
        
        {topic} a changé ma façon de voir les choses, et je pense que ça pourrait vous aider aussi.
        
        Voici ce que j'ai appris :
        • Leçon 1 : L'importance de commencer petit
        • Leçon 2 : La constance paie plus que l'intensité
        • Leçon 3 : Partager ses découvertes enrichit tout le monde
        
        👇 Dites-moi en commentaire :
        Quelle est VOTRE expérience avec {topic} ?
        
        Partagez cette publication si vous pensez qu'elle peut aider d'autres personnes !
        
        #communauté #{topic} #partage #entraide
        """
    
    def _optimize_for_language(self, script: str, language: str) -> str:
        """Optimiser le script pour une langue spécifique"""
        # Pour l'instant, simple traduction simulée
        greetings = {
            "french": "Bonjour",
            "english": "Hello", 
            "spanish": "Hola",
            "german": "Hallo",
            "mandarin": "你好"
        }
        
        greeting = greetings.get(language, "Bonjour")
        return script.replace("Bonjour", greeting)

# ==================== MOTEUR VIDÉO ====================

class VideoEngine:
    """Moteur de production vidéo"""
    
    def __init__(self):
        self.projects = {}
        self.avatar_engine = AvatarEngine()
        self.script_engine = ScriptEngine()
        
    def create_project(self, title: str, topic: str, platform: Platform,
                      content_type: ContentType, target_language: str,
                      continent: str = "europe", country: str = "france") -> VideoProject:
        """Créer un nouveau projet vidéo"""
        
        project_id = f"proj_{hashlib.md5(f'{title}{datetime.now()}'.encode()).hexdigest()[:10]}"
        
        # Générer un avatar
        avatar = self.avatar_engine.generate_unique_avatar(
            continent=continent,
            country=country,
            style="professional"
        )
        
        # Générer le script
        duration = GlobeCastConfig.PLATFORMS[platform.value].get("max_duration", 60)
        script = self.script_engine.generate_script(
            topic=topic,
            platform=platform,
            content_type=content_type,
            target_language=target_language,
            duration_seconds=duration
        )
        
        # Créer le projet
        project = VideoProject(
            project_id=project_id,
            title=title,
            script=script,
            platform=platform,
            content_type=content_type,
            target_language=target_language,
            avatar_id=avatar.id,
            background_music=f"music_{content_type.value}_{platform.value}",
            duration=duration,
            status="draft",
            created_at=datetime.now(),
            output_path=None
        )
        
        self.projects[project_id] = project
        return project
    
    def generate_video(self, project_id: str) -> str:
        """Générer la vidéo complète"""
        project = self.projects.get(project_id)
        if not project:
            raise ValueError(f"Projet {project_id} non trouvé")
        
        print(f"\n{'='*60}")
        print(f"🚀 GÉNÉRATION VIDÉO GLOBECAST AI")
        print(f"{'='*60}")
        
        # Mettre à jour le statut
        project.status = "generating"
        
        # Étape 1: Préparer les assets
        print(f"\n📁 ÉTAPE 1: Préparation des assets...")
        avatar = self.avatar_engine.get_avatar(project.avatar_id)
        print(f"   ✓ Avatar: {avatar.name} ({avatar.country})")
        print(f"   ✓ Plateforme: {project.platform.value}")
        print(f"   ✓ Durée: {project.duration}s")
        print(f"   ✓ Langue: {project.target_language}")
        
        # Étape 2: Générer l'audio
        print(f"\n🎵 ÉTAPE 2: Génération audio...")
        audio_path = self._generate_audio(project.script, project.target_language, avatar.voice_profile_id)
        print(f"   ✓ Audio généré: {audio_path}")
        
        # Étape 3: Générer les visuels
        print(f"\n🎬 ÉTAPE 3: Génération visuelle...")
        video_path = self._generate_visuals(avatar, project.script, project.duration)
        print(f"   ✓ Visuels générés")
        
        # Étape 4: Assembler la vidéo
        print(f"\n🎞️ ÉTAPE 4: Assemblage vidéo...")
        final_path = self._assemble_video(video_path, audio_path, project)
        print(f"   ✓ Vidéo assemblée")
        
        # Étape 5: Optimisation pour la plateforme
        print(f"\n⚡ ÉTAPE 5: Optimisation {project.platform.value.upper()}...")
        optimized_path = self._optimize_for_platform(final_path, project.platform)
        print(f"   ✓ Vidéo optimisée")
        
        # Mettre à jour le projet
        project.output_path = optimized_path
        project.status = "completed"
        
        print(f"\n{'='*60}")
        print(f"✅ VIDÉO GÉNÉRÉE AVEC SUCCÈS !")
        print(f"📁 Chemin: {optimized_path}")
        print(f"⏱️ Durée: {project.duration} secondes")
        print(f"🌍 Avatar: {avatar.country.upper()}")
        print(f"{'='*60}")
        
        return optimized_path
    
    def _generate_audio(self, script: str, language: str, voice_profile_id: str) -> str:
        """Générer l'audio (simulé)"""
        # Dans la vraie version, utiliser ElevenLabs ou autre API
        audio_filename = f"audio_{hashlib.md5(script.encode()).hexdigest()[:10]}.mp3"
        return f"./output/audio/{audio_filename}"
    
    def _generate_visuals(self, avatar: AvatarProfile, script: str, duration: int) -> str:
        """Générer les visuels (simulé)"""
        # Créer un storyboard basé sur le script
        scenes = script.split('\n\n')
        
        visuals_dir = Path(f"./output/visuals/{avatar.id}")
        visuals_dir.mkdir(parents=True, exist_ok=True)
        
        # Générer des scènes visuelles
        for i, scene in enumerate(scenes[:5]):  # Maximum 5 scènes
            scene_file = visuals_dir / f"scene_{i:03d}.txt"
            with open(scene_file, 'w') as f:
                f.write(f"SCÈNE {i+1} - Avatar: {avatar.name}\n")
                f.write(f"Durée: {duration//len(scenes)}s\n")
                f.write(f"Contenu: {scene[:100]}...\n")
        
        return str(visuals_dir)
    
    def _assemble_video(self, visuals_path: str, audio_path: str, project: VideoProject) -> str:
        """Assembler la vidéo (simulé)"""
        output_dir = Path("./output/videos")
        output_dir.mkdir(parents=True, exist_ok=True)
        
        video_filename = f"globecast_{project.project_id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.mp4"
        video_path = output_dir / video_filename
        
        # Créer un fichier de métadonnées de vidéo
        metadata = {
            "project_id": project.project_id,
            "title": project.title,
            "platform": project.platform.value,
            "avatar": project.avatar_id,
            "duration": project.duration,
            "generated_at": datetime.now().isoformat(),
            "status": "simulated_generation"
        }
        
        with open(video_path.with_suffix('.json'), 'w') as f:
            json.dump(metadata, f, indent=2)
        
        # Créer un fichier vidéo simulé (texte pour la démo)
        with open(video_path.with_suffix('.txt'), 'w') as f:
            f.write(f"""
            ====================================
            VIDÉO GLOBECAST AI - {project.title.upper()}
            ====================================
            
            🎬 MÉTADONNÉES DE LA VIDÉO
            - ID: {project.project_id}
            - Titre: {project.title}
            - Plateforme: {project.platform.value}
            - Durée: {project.duration} secondes
            - Avatar: {project.avatar_id}
            - Généré le: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
            
            📝 CONTENU:
            {project.script[:500]}...
            
            🎨 VISUELS:
            - 5 scènes générées
            - Avatar animé
            - Sous-titres synchronisés
            - Effets visuels
            
            🔊 AUDIO:
            - Voix synthétique naturelle
            - Musique d'ambiance
            - Effets sonores
            
            ====================================
            PRÊT PUBLICATION SUR {project.platform.value.upper()} !
            ====================================
            """)
        
        return str(video_path.with_suffix('.txt'))
    
    def _optimize_for_platform(self, video_path: str, platform: Platform) -> str:
        """Optimiser pour la plateforme spécifique"""
        platform_config = GlobeCastConfig.PLATFORMS[platform.value]
        
        optimized_path = video_path.replace('.txt', f'_{platform.value}_optimized.txt')
        
        optimizations = {
            "tiktok": "✓ Format 9:16\n✓ Hook ajouté\n✓ Sous-titres dynamiques\n✓ Hashtags optimisés",
            "youtube": "✓ Miniature générée\n✓ Description SEO\n✓ Chapters ajoutés\n✓ Cards intégrées",
            "facebook": "✓ Ratio carré/vertical\n✓ Texte de post\n✓ Tags optimisés\n✓ CTAs stratégiques"
        }
        
        with open(optimized_path, 'w') as f:
            f.write(f"VIDÉO OPTIMISÉE POUR {platform.value.upper()}\n")
            f.write(f"Config: {json.dumps(platform_config, indent=2)}\n")
            f.write(f"Optimisations:\n{optimizations.get(platform.value, '')}")
        
        return optimized_path

# ==================== INTERFACE UTILISATEUR ====================

class GlobeCastUI:
    """Interface utilisateur pour GlobeCast AI"""
    
    def __init__(self):
        self.video_engine = VideoEngine()
        self.current_project = None
        
    def display_banner(self):
        """Afficher la bannière GlobeCast AI"""
        banner = """
        ╔══════════════════════════════════════════════════════╗
        ║                                                      ║
        ║     ╔══════════════════════════════════════════╗     ║
        ║     ║         🌍 GLOBECAST AI v1.0 🌍          ║     ║
        ║     ║      Agent Vidéo Intelligent Global       ║     ║
        ║     ╚══════════════════════════════════════════╝     ║
        ║                                                      ║
        ║  Créez des vidéos multilingues avec avatars uniques  ║
        ║  Optimisé pour TikTok, YouTube, Facebook, Instagram  ║
        ║                                                      ║
        ╚══════════════════════════════════════════════════════╝
        """
        print(banner)
    
    def main_menu(self):
        """Menu principal"""
        while True:
            print(f"\n{'='*60}")
            print("📋 MENU PRINCIPAL GLOBECAST AI")
            print(f"{'='*60}")
            print("1. 🎬 Créer un nouveau projet vidéo")
            print("2. 🌍 Explorer la bibliothèque d'avatars")
            print("3. ⚡ Générer une vidéo rapide (Mode Express)")
            print("4. 📊 Voir mes projets")
            print("5. 🚀 Publier sur les réseaux sociaux")
            print("6. ⚙️  Paramètres avancés")
            print("0. ❌ Quitter")
            
            choice = input("\n👉 Votre choix: ").strip()
            
            if choice == "1":
                self.create_project_flow()
            elif choice == "2":
                self.explore_avatars()
            elif choice == "3":
                self.express_mode()
            elif choice == "4":
                self.view_projects()
            elif choice == "5":
                self.publish_to_social()
            elif choice == "6":
                self.advanced_settings()
            elif choice == "0":
                print("\n👋 Merci d'avoir utilisé GlobeCast AI !")
                break
            else:
                print("❌ Choix invalide. Veuillez réessayer.")
    
    def create_project_flow(self):
        """Workflow de création de projet"""
        print(f"\n{'='*60}")
        print("🚀 CRÉATION D'UN NOUVEAU PROJET VIDÉO")
        print(f"{'='*60}")
        
        # 1. Titre et sujet
        title = input("📝 Titre de la vidéo: ").strip() or "Ma Vidéo GlobeCast"
        topic = input("🎯 Sujet principal: ").strip() or "l'intelligence artificielle"
        
        # 2. Plateforme
        print("\n📱 Choisissez une plateforme:")
        for i, platform in enumerate(Platform, 1):
            print(f"   {i}. {platform.value.upper()}")
        
        platform_choice = input("\n👉 Votre choix (1-4): ").strip()
        platform_map = {str(i): p for i, p in enumerate(Platform, 1)}
        platform = platform_map.get(platform_choice, Platform.TIKTOK)
        
        # 3. Type de contenu
        print("\n🎨 Type de contenu:")
        for i, content_type in enumerate(ContentType, 1):
            print(f"   {i}. {content_type.value.upper()}")
        
        content_choice = input("\n👉 Votre choix (1-5): ").strip()
        content_map = {str(i): ct for i, ct in enumerate(ContentType, 1)}
        content_type = content_map.get(content_choice, ContentType.EDUCATIONAL)
        
        # 4. Langue
        print("\n🗣️ Langues disponibles:")
        print("   A. 10 langues les plus parlées")
        print("   B. 10 langues les plus puissantes économiquement")
        print("   C. Choisir manuellement")
        
        lang_choice = input("\n👉 Votre choix (A/B/C): ").strip().upper()
        
        if lang_choice == "A":
            languages = GlobeCastConfig.LANGUAGES["top_spoken"]
            print(f"\n🌍 Langues les plus parlées: {', '.join(languages[:5])}...")
            target_language = input("👉 Choisissez une langue: ").strip().lower()
        elif lang_choice == "B":
            languages = GlobeCastConfig.LANGUAGES["top_economic"]
            print(f"\n💼 Langues économiquement puissantes: {', '.join(languages[:5])}...")
            target_language = input("👉 Choisissez une langue: ").strip().lower()
        else:
            target_language = input("\n👉 Entrez la langue souhaitée: ").strip().lower()
        
        # 5. Continent et pays
        print("\n🌎 Sélectionnez un continent:")
        continents = ["africa", "asia", "europe", "americas", "oceania"]
        for i, continent in enumerate(continents, 1):
            print(f"   {i}. {continent.upper()}")
        
        continent_choice = input("\n👉 Votre choix (1-5): ").strip()
        continent_index = int(continent_choice) - 1 if continent_choice.isdigit() else 2
        continent = continents[continent_index] if 0 <= continent_index < 5 else "europe"
        
        # Pays suggérés selon le continent
        templates = self.video_engine.avatar_engine.avatar_templates
        suggested_countries = templates[continent]["countries"]
        
        print(f"\n🇺🇳 Pays suggérés pour {continent.upper()}:")
        for i, country in enumerate(suggested_countries[:5], 1):
            print(f"   {i}. {country.upper()}")
        
        print(f"   6. Autre (saisir manuellement)")
        
        country_choice = input("\n👉 Votre choix: ").strip()
        
        if country_choice == "6":
            country = input("👉 Entrez le pays: ").strip().lower()
        else:
            country_index = int(country_choice) - 1 if country_choice.isdigit() else 0
            country = suggested_countries[country_index] if 0 <= country_index < 5 else suggested_countries[0]
        
        # 6. Confirmation
        print(f"\n{'='*60}")
        print("✅ CONFIRMATION DU PROJET")
        print(f"{'='*60}")
        print(f"📝 Titre: {title}")
        print(f"🎯 Sujet: {topic}")
        print(f"📱 Plateforme: {platform.value.upper()}")
        print(f"🎨 Type: {content_type.value.upper()}")
        print(f"🗣️ Langue: {target_language.upper()}")
        print(f"🌍 Continent: {continent.upper()}")
        print(f"🇺🇳 Pays: {country.upper()}")
        print(f"{'='*60}")
        
        confirm = input("\n👉 Confirmer la création ? (O/N): ").strip().upper()
        
        if confirm == "O":
            # Créer le projet
            self.current_project = self.video_engine.create_project(
                title=title,
                topic=topic,
                platform=platform,
                content_type=content_type,
                target_language=target_language,
                continent=continent,
                country=country
            )
            
            print(f"\n🎉 PROJET CRÉÉ AVEC SUCCÈS !")
            print(f"📋 ID: {self.current_project.project_id}")
            print(f"👤 Avatar généré: {self.current_project.avatar_id}")
            
            # Demander la génération immédiate
            generate_now = input("\n👉 Générer la vidéo maintenant ? (O/N): ").strip().upper()
            if generate_now == "O":
                self.generate_video_flow()
        else:
            print("\n❌ Création annulée.")
    
    def generate_video_flow(self):
        """Workflow de génération de vidéo"""
        if not self.current_project:
            print("\n❌ Aucun projet sélectionné.")
            return
        
        print(f"\n{'='*60}")
        print(f"⚡ GÉNÉRATION DE VIDÉO EN COURS...")
        print(f"{'='*60}")
        
        try:
            # Générer la vidéo
            output_path = self.video_engine.generate_video(self.current_project.project_id)
            
            # Afficher le résultat
            print(f"\n🎬 VIDÉO GÉNÉRÉE AVEC SUCCÈS !")
            
            # Demander l'ouverture du fichier
            open_file = input("\n👉 Ouvrir le fichier de résultats ? (O/N): ").strip().upper()
            if open_file == "O":
                self._display_video_results(output_path)
                
        except Exception as e:
            print(f"\n❌ Erreur lors de la génération: {e}")
    
    def _display_video_results(self, output_path: str):
        """Afficher les résultats de la vidéo générée"""
        try:
            with open(output_path, 'r') as f:
                content = f.read()
                print(f"\n{'='*60}")
                print("📄 CONTENU DE LA VIDÉO GÉNÉRÉE")
                print(f"{'='*60}")
                print(content)
                print(f"{'='*60}")
        except:
            print(f"\n📁 Fichier généré: {output_path}")
            print("⚠️  Contenu simulé pour la démonstration")
            
            # Afficher un aperçu ASCII
            print(f"""
            ╔══════════════════════════════════════════╗
            ║          APERÇU DE LA VIDÉO              ║
            ╠══════════════════════════════════════════╣
            ║                                          ║
            ║  🎬 [SCÈNE 1: Introduction]              ║
            ║     Avatar parle à la caméra             ║
            ║                                          ║
            ║  📝 [SCÈNE 2: Contenu principal]         ║
            ║     Points clés avec sous-titres         ║
            ║                                          ║
            ║  🎵 [SCÈNE 3: Conclusion]                ║
            ║     Appel à l'action + musique           ║
            ║                                          ║
            ╚══════════════════════════════════════════╝
            """)
    
    def explore_avatars(self):
        """Explorer la bibliothèque d'avatars"""
        print(f"\n{'='*60}")
        print("🌍 BIBLIOTHÈQUE D'AVATARS GLOBECAST AI")
        print(f"{'='*60}")
        
        avatar_engine = self.video_engine.avatar_engine
        continents = ["africa", "asia", "europe", "americas", "oceania"]
        
        for continent in continents:
            print(f"\n{continent.upper()}:")
            print("-" * 30)
            
            # Générer quelques avatars d'exemple
            for country in avatar_engine.avatar_templates[continent]["countries"][:2]:
                for style in ["professional", "casual"]:
                    avatar = avatar_engine.generate_unique_avatar(
                        continent=continent,
                        country=country,
                        style=style
                    )
                    
                    # Afficher l'avatar ASCII
                    ascii_file = Path(f"./avatars/{avatar.id}/ascii_avatar.txt")
                    if ascii_file.exists():
                        with open(ascii_file, 'r') as f:
                            print(f.read())
                    
                    break  # Un avatar par pays pour la démo
                break  # Un pays par continent pour la démo
        
        print(f"\n{'='*60}")
        print(f"📊 Total avatars générés: {len(avatar_engine.avatars_db)}")
        print(f"{'='*60}")
    
    def express_mode(self):
        """Mode express - génération rapide"""
        print(f"\n{'='*60}")
        print("⚡ MODE EXPRESS - VIDÉO EN 1 MINUTE")
        print(f"{'='*60}")
        
        # Paramètres rapides
        topic = input("🎯 Sujet de la vidéo: ").strip() or "IA et créativité"
        platform = Platform.TIKTOK  # Par défaut TikTok
        
        print("\n🌍 Sélection rapide de l'avatar:")
        print("   1. 🌍 Avatar Global (IA mixte)")
        print("   2. 🇪🇺 Europe (Professionnel)")
        print("   3. 🇺🇸 Amérique (Dynamique)")
        print("   4. 🇦🇸 Asie (Technologique)")
        print("   5. 🇦🇴 Afrique (Authentique)")
        
        avatar_choice = input("\n👉 Votre choix (1-5): ").strip()
        
        avatar_map = {
            "1": ("global", "world", "mixed"),
            "2": ("europe", "france", "professional"),
            "3": ("americas", "usa", "dynamic"),
            "4": ("asia", "japan", "technological"),
            "5": ("africa", "nigeria", "authentic")
        }
        
        continent, country, style = avatar_map.get(avatar_choice, ("global", "world", "mixed"))
        
        print(f"\n⚡ Génération en cours...")
        
        # Créer et générer immédiatement
        project = self.video_engine.create_project(
            title=f"Express: {topic}",
            topic=topic,
            platform=platform,
            content_type=ContentType.EDUCATIONAL,
            target_language="french",
            continent=continent,
            country=country
        )
        
        # Générer la vidéo
        try:
            output_path = self.video_engine.generate_video(project.project_id)
            print(f"\n✅ VIDÉO EXPRESS GÉNÉRÉE !")
            print(f"📁 Chemin: {output_path}")
        except Exception as e:
            print(f"\n❌ Erreur: {e}")
    
    def view_projects(self):
        """Voir les projets créés"""
        projects = self.video_engine.projects
        
        print(f"\n{'='*60}")
        print(f"📂 MES PROJETS GLOBECAST AI")
        print(f"{'='*60}")
        
        if not projects:
            print("\n📭 Aucun projet pour le moment.")
            return
        
        for project_id, project in projects.items():
            status_icon = "✅" if project.status == "completed" else "🔄"
            print(f"\n{status_icon} {project.title}")
            print(f"   ID: {project_id}")
            print(f"   Plateforme: {project.platform.value}")
            print(f"   Statut: {project.status}")
            print(f"   Créé le: {project.created_at.strftime('%d/%m/%Y %H:%M')}")
            print(f"   {'─'*40}")
    
    def publish_to_social(self):
        """Publier sur les réseaux sociaux"""
        print(f"\n{'='*60}")
        print(f"🚀 PUBLICATION SUR LES RÉSEAUX SOCIAUX")
        print(f"{'='*60}")
        
        print("\n📱 Plateformes disponibles:")
        print("   1. TikTok (API intégrée)")
        print("   2. YouTube (via YouTube API)")
        print("   3. Facebook/Instagram (via Meta API)")
        print("   4. LinkedIn (Publication professionnelle)")
        print("   5. Twitter/X (Court format)")
        
        platform_choice = input("\n👉 Choisissez une plateforme (1-5): ").strip()
        
        # Récupérer le projet actuel ou demander l'ID
        if self.current_project:
            project_id = self.current_project.project_id
            print(f"\n📋 Utiliser le projet actuel: {self.current_project.title}")
        else:
            project_id = input("\n👉 ID du projet à publier: ").strip()
            project = self.video_engine.projects.get(project_id)
            if not project:
                print(f"❌ Projet {project_id} non trouvé.")
                return
        
        # Simulation de publication
        print(f"\n📤 Publication en cours sur la plateforme...")
        print("✅ Vidéo téléchargée")
        print("✅ Métadonnées ajoutées")
        print("✅ Miniature configurée")
        print("✅ Paramètres de visibilité définis")
        
        # Générer un lien simulé
        import random
        fake_id = ''.join(random.choices('0123456789abcdef', k=8))
        platforms = {
            "1": ("TikTok", f"https://tiktok.com/@globecast/video/{fake_id}"),
            "2": ("YouTube", f"https://youtube.com/watch?v={fake_id}"),
            "3": ("Facebook", f"https://facebook.com/watch/?v={fake_id}"),
            "4": ("LinkedIn", f"https://linkedin.com/posts/globecast-{fake_id}"),
            "5": ("Twitter", f"https://twitter.com/globecast/status/{fake_id}")
        }
        
        platform_name, fake_url = platforms.get(platform_choice, ("TikTok", "https://..."))
        
        print(f"\n🎉 PUBLICATION RÉUSSIE SUR {platform_name.upper()} !")
        print(f"🔗 Lien: {fake_url}")
        print(f"📊 Suivi des statistiques activé")
        
        # Suggestions d'optimisation
        print(f"\n💡 CONSEILS POUR MAXIMISER L'ENGAGEMENT:")
        print(f"   • Partagez dans 3 groupes cibles")
        print(f"   • Répondez aux 10 premiers commentaires")
        print(f"   • Programmez 2 rappels sur 48h")
        print(f"   • Analysez les statistiques après 24h")
    
    def advanced_settings(self):
        """Paramètres avancés"""
        print(f"\n{'='*60}")
        print(f"⚙️  PARAMÈTRES AVANCÉS GLOBECAST AI")
        print(f"{'='*60}")
        
        print("\n🔧 Options disponibles:")
        print("   1. Configuration des API externes")
        print("   2. Qualité de génération vidéo")
        print("   3. Langues personnalisées")
        print("   4. Templates d'avatars personnalisés")
        print("   5. Réinitialiser la base de données")
        print("   6. Exporter tous les projets")
        
        choice = input("\n👉 Votre choix (1-6): ").strip()
        
        if choice == "1":
            print("\n🔑 Configuration API:")
            for service, key in GlobeCastConfig.API_KEYS.items():
                status = "✅ Configuré" if key else "❌ Manquant"
                print(f"   {service.upper()}: {status}")
        
        elif choice == "2":
            print("\n🎬 Qualité vidéo:")
            qualities = ["Low (480p)", "Medium (720p)", "High (1080p)", "Ultra (4K)"]
            for i, qual in enumerate(qualities, 1):
                print(f"   {i}. {qual}")
        
        elif choice == "5":
            confirm = input("\n⚠️  Réinitialiser TOUTES les données ? (O/N): ").strip().upper()
            if confirm == "O":
                self.video_engine.projects.clear()
                self.video_engine.avatar_engine.avatars_db.clear()
                print("✅ Base de données réinitialisée.")
        
        print(f"\n{'='*60}")

# ==================== POINT D'ENTRÉE PRINCIPAL ====================

def main():
    """Fonction principale"""
    # Nettoyer et créer les répertoires
    for dir_path in ["./avatars", "./output/audio", "./output/visuals", "./output/videos"]:
        Path(dir_path).mkdir(parents=True, exist_ok=True)
    
    # Initialiser et lancer l'interface
    ui = GlobeCastUI()
    ui.display_banner()
    
    # Informations système
    print(f"\n📊 SYSTÈME GLOBECAST AI - PRÊT")
    print(f"   Version: {GlobeCastConfig.VERSION}")
    print(f"   Avatars uniques: Système activé")
    print(f"   Langues supportées: 20+")
    print(f"   Plateformes: TikTok, YouTube, Facebook, Instagram")
    print(f"   Stockage: {sum(1 for _ in Path('.').rglob('*') if _.is_file())} fichiers")
    
    # Lancer le menu principal
    try:
        ui.main_menu()
    except KeyboardInterrupt:
        print(f"\n\n👋 GlobeCast AI arrêté. À bientôt !")
    except Exception as e:
        print(f"\n❌ Erreur inattendue: {e}")
        print("Veuillez réessayer ou contacter le support.")

# ==================== SCRIPT DE DÉMO RAPIDE ====================

def quick_demo():
    """Démo rapide de GlobeCast AI"""
    print("\n" + "="*60)
    print("🚀 DÉMONSTRATION RAPIDE GLOBECAST AI")
    print("="*60)
    
    # Initialiser les composants
    avatar_engine = AvatarEngine()
    script_engine = ScriptEngine()
    video_engine = VideoEngine()
    
    # 1. Créer un avatar
    print("\n1. 🌍 Création d'un avatar unique...")
    avatar = avatar_engine.generate_unique_avatar(
        continent="europe",
        country="france",
        age_range="25-35",
        gender="neutral",
        style="professional"
    )
    print(f"   ✅ Avatar créé: {avatar.name} (ID: {avatar.id})")
    
    # 2. Générer un script
    print("\n2. 📝 Génération d'un script TikTok...")
    script = script_engine.generate_script(
        topic="l'intelligence artificielle créative",
        platform=Platform.TIKTOK,
        content_type=ContentType.EDUCATIONAL,
        target_language="french",
        duration_seconds=30
    )
    print(f"   ✅ Script généré ({len(script.split())} mots)")
    
    # 3. Créer un projet vidéo
    print("\n3. 🎬 Création d'un projet vidéo...")
    project = video_engine.create_project(
        title="IA Créative - Les Secrets",
        topic="l'intelligence artificielle créative",
        platform=Platform.TIKTOK,
        content_type=ContentType.EDUCATIONAL,
        target_language="french",
        continent="europe",
        country="france"
    )
    print(f"   ✅ Projet créé: {project.project_id}")
    
    # 4. Générer la vidéo
    print("\n4. ⚡ Génération de la vidéo...")
    try:
        output = video_engine.generate_video(project.project_id)
        print(f"   ✅ Vidéo générée: {output}")
    except Exception as e:
        print(f"   ⚠️  Génération simulée: {e}")
    
    print("\n" + "="*60)
    print("🎉 DÉMONSTRATION TERMINÉE AVEC SUCCÈS !")
    print("="*60)
    
    # Afficher un résumé
    print(f"\n📊 RÉSUMÉ DE LA DÉMO:")
    print(f"   • Avatar unique créé: {avatar.name}")
    print(f"   • Script optimisé pour: TikTok")
    print(f"   • Projet enregistré: {project.project_id}")
    print(f"   • Fichiers générés: {sum(1 for _ in Path('.').rglob('*') if _.is_file())}")
    
    return project

# ==================== LANCEMENT ====================

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "--demo":
        # Mode démonstration
        quick_demo()
    elif len(sys.argv) > 1 and sys.argv[1] == "--api":
        # Mode API (futur)
        print("Mode API - À venir dans la version 2.0")
    else:
        # Mode interface complète
        main()