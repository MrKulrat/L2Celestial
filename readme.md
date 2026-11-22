```
██╗     ██████╗      ██╗    ███╗   ███╗ ██████╗ ██████╗ ██╗██╗   ██╗███████╗
██║     ╚════██╗     ██║    ████╗ ████║██╔═══██╗██╔══██╗██║██║   ██║██╔════╝
██║      █████╔╝     ██║    ██╔████╔██║██║   ██║██████╔╝██║██║   ██║███████╗
██║     ██╔═══╝ ██   ██║    ██║╚██╔╝██║██║   ██║██╔══██╗██║██║   ██║╚════██║
███████╗███████╗╚█████╔╝    ██║ ╚═╝ ██║╚██████╔╝██████╔╝██║╚██████╔╝███████║
╚══════╝╚══════╝ ╚════╝     ╚═╝     ╚═╝ ╚═════╝ ╚═════╝ ╚═╝ ╚═════╝ ╚══════╝
         ___     _        _   _      _   ___         _   _
        / __|___| |___ __| |_(_)__ _| | |   \ ___ __| |_(_)_ _ _  _
       | (__/ -_) / -_|_-<  _| / _` | | | |) / -_|_-<  _| | ' \ || |
        \___\___|_\___/__/\__|_\__,_|_| |___/\___/__/\__|_|_||_\_, |
                                                               |__/

[root@aden ~]# cat /etc/l2j-release
-----------------------------------------------------------------------------
 PROJECT    :: L2J_Mobius_Essence_10.3_CelestialDestiny
 CHRONICLE  :: Lineage II Essence - Celestial Destiny
 RELEASE    :: 29.07.2026
 PROTOCOL   :: 563
 RUNTIME    :: Java - MySQL - LoginServer + GameServer
 LICENSE    :: GPLv3 inherited - MIT for L2JMobius development
 SOURCE     :: https://gitlab.com/MobiusDevelopment/L2J_Mobius
 WEBSITE    :: https://l2jmobius.org
 WIKI       :: https://l2jmobius.org/wiki/
 FORUM      :: https://l2jmobius.org/forum/
 DISCORD    :: https://discord.gg/bGeNBqv
-----------------------------------------------------------------------------
[root@aden ~]# ./gameserver --status
 >> server-side only. no client modifications. no client distribution.
 >> the goal: an original, unmodified game experience. actually playable.
```

# Celestial Destiny Patch Notes Checklist

Everything the official Lineage II Essence: Celestial Destiny patch notes introduced or changed.  
Items marked *(client)* are handled by the game client and need no server work.

## Cross-Server War

### Overview

- ⬜ A new feature, Cross-Server War, is coming to both Essence and Special servers. Each Cross-Server War season begins every Wednesday at 6:30 AM and runs until 12:00 AM the following Wednesday. From 12:00 AM to 6:30 AM, rankings are calculated and any points earned during this period do not count toward the current season
- ⬜ Note: despite its name, Cross-Server War does not feature direct battles between different servers. Each server takes part in its own instance, meaning players from different servers never encounter one another. However, individual and server rankings are shared across all Essence and Special servers and these rankings determine the season's winners and rewards
- ⬜ Both the individual and server rankings are based on the total Cross-Server War Points earned by the top 100 characters on each server
- ⬜ Cross-Server War Points can be earned by completing missions in the Dark Stronghold, participating in the Dark Legion Invasion and landing the final blow on bosses
- ⬜ Rewards are based on your position in the individual rankings and can be claimed from the Cross-Server War tab. The #1 ranked character receives the Legate's Power effect, granting additional bonuses, along with an exclusive emblem
- ⬜ In addition, your server's ranking affects the appearance of the town of Aden and the chance for Legate of Darkness Kain Van Halter to appear during the Battle with Kain

### Dark Stronghold

- ⬜ The Dark Stronghold is a new Special Hunting Zone available to characters level 85 and above through the Special Hunting Zones menu. Entry is free, with 1 hour of daily hunting time available by default. Up to 2 additional hours can also be obtained
- ⬜ Each server enters its own instance of the Dark Stronghold, where players work together to defeat monsters and bosses while earning Cross-Server War Points. No experience is lost upon death in either PvP or PvE within the zone
- ⬜ As players explore the Stronghold, they can develop the headquarters of the allied Legion, increasing its level. Higher headquarters levels provide stronger support effects and expand their area of influence. Defeating certain enemies also increases the number of players who can enter the Inner Stronghold
- ⬜ Every hour, one of the Four Sires appears inside the Inner Stronghold and remains there until the 29-minute mark. Once a Sire appears, additional monsters begin spawning throughout the outer areas of the Stronghold
- ⬜ Players may also encounter the Battlefield Ghost and other powerful bosses. Defeating them rewards Cross-Server War Points, Dark Coins and various other valuable rewards
- ⬜ The Dark Stronghold also features daily missions that reward Red Lanterns, Cross-Server War Points and other useful items
- ⬜ Dark Coins can be exchanged for valuable rewards, including Reward Chests, Doll Summon Coupons, the Legion Cloak and many other useful items

## Trickster

- ⬜ New attack skills have been added

| Skill grade | Skill name | Effect |
|---|---|---|
| Common | Cunning Shot | Attacks the enemy. Power 9,440. Has a 20% chance to deal 1 additional attack.; Ignores 10% of the target's defense. |
| Enhanced | Cunning Throw | Attacks the target twice. Power 11,918.; Ignores Shield Defense.; Ignores 10% of the target's defense. |
| Rare | Cunning Arrow | Attacks the target and nearby enemies. Power 12,513.; Ignores 10% of the target's defense.; In PvP: attacks up to 4 targets.; In PvE: attacks up to 4 targets. |
| Rare | Cunning Arrest | Applies Cunning Method to the enemy. It triggers after 6 sec. Attacks the enemy twice. Power 13,764.; Ignores 20% of the target's defense.; In PvP: attacks up to 8 targets.; In PvE: attacks up to 8 targets.; Cunning Method (duration: 6 sec.); If the target is a player, Guardian or servitor, when the debuff expires, attacks enemies with 6,000 power and applies one of the following effects with a certain chance.; Pull (trigger rate: 40%); Pulls enemies.; Hold (trigger rate: 40%, duration: 3 sec.); Immobilizes enemies.; Pull and Hold (trigger rate: 20%, duration: 3 sec.); Pulls and immobilizes enemies.; In PvP: attacks up to 20 targets; In PvE: attacks up to 20 targets.; If the target is an NPC or monster, the anomaly is not applied; instead, an explosion deals damage to enemies. Power 6,000. |
| Rare | Soul Wound | Attacks the target and nearby enemies twice. Power 10,950. Has a certain chance to apply Soul Rift.; Ignores 15% of the target's defense.; Soul Rift (duration: 12 sec.); P./ M. Atk. -24%; P. Skill Critical Damage -12%; P. Skill Power -6%; Bow Resistance -10%; In PvP: attacks up to 8 targets.; In PvE: attacks up to 8 targets. |

- ⬜ In the Transcendent instance zone, Cunning Shot and Cunning Throw are enhanced and become Transcendent Cunning Shot and Transcendent Cunning Throw respectively
- ⬜ Cunning Arrest replaces the existing Chain Arrest
- ⬜ The effect of Cunning Method is as follows:

| Effect |
|---|
| If the target is a player, Guardian or servitor, when the debuff expires, attacks enemies with 6,000 power and applies one of the following effects with a certain chance.; Pull (trigger rate: 40%); Pulls enemies.; Hold (trigger rate: 40%, duration: 3 sec.); Immobilizes enemies.; Pull and Hold (trigger rate: 20%, duration: 3 sec.); Pulls and immobilizes enemies.; In PvP: attacks up to 20 targets; In PvE: attacks up to 20 targets.; If the target is an NPC or monster, the anomaly is not applied; instead, an explosion deals damage to enemies. Power 6,000. |

- ⬜ The effect of Soul Rift is as follows:

| Effect |
|---|
| P./ M. Atk. -24%; P. Skill Critical Damage -12%; P. Skill Power -6%; Bow Resistance -10% |

- ⬜ New buffs have been added

| Skill grade | Skill name | Effect |
|---|---|---|
| Enhanced | Expert Sense | P. Atk. +5%; P. Atk. +1,000; <Skill enhancement>; Cunning Arrow to Cunning Arrow: Sense; Increases the number of targets.; Has a certain chance to trigger an additional attack. |
| Superior | Expert Focus | P. Atk. +2,200; P. Accuracy +20; P. Skill Critical Rate +30%; P. Skill Critical Damage +20%; PvE damage +5%; <Skill enhancement>; Cunning Throw to Cunning Throw: Focus; Decreases casting time.; Adds the Archery Domination effect. |
| Rare | Expert Advantage | Max HP +30%; P. Atk. +25%; Atk. Spd. +200; P. Skill Power +15%; Bow damage bonus +10%; <Skill enhancement>; Cunning Shot to Cunning Shot: Advantage; Decreases casting time.; Decreases cooldown.; Increases the number of attacks. |

- ⬜ The effects of the Cunning Arrow: Sense, Cunning Throw: Focus and Cunning Shot: Advantage skills enhanced by buffs are listed below

| Skill grade | Skill name | Effect |
|---|---|---|
| Common | Cunning Shot: Advantage | Attacks the enemy twice. Power 9,440. Has a 40% chance to deal 1 additional attack.; Ignores 10% of the target's defense. |
| Enhanced | Cunning Throw: Focus | Attacks twice. Power 11,918. Has a certain chance to apply Shooting Domination; Ignores Shield Defense.; Ignores 15% of the target's defense.; Shooting Domination (trigger rate: 2%, duration: 6 sec.) to the caster.; P. Atk. +10%; Using Cunning Throw: Focus has a certain chance to knock the enemy back. |
| Rare | Cunning Arrow: Sense | Attacks the target and nearby enemies. Power 12,513. Triggers Arrow Rain.; Ignores 15% of the target's defense.; In PvP: attacks up to 8 targets.; In PvE: attacks up to 8 targets.; Arrow Fall (trigger rate: 25%); Deals 2 additional attacks to the target and nearby enemies. Power 7,500.; Ignores 15% of the target's defense.; In PvP: attacks up to 16 targets.; In PvE: attacks up to 16 targets. |

- ⬜ Two new buffs that increase the chance to obtain a soul have been added

| Skill grade | Skill name | Effect |
|---|---|---|
| Enhanced | Light Soul Connection | Chance to obtain a Light Soul +30%; P. Atk. +300 |
| Enhanced | Shadow Soul Connection | Chance to obtain a Dark Soul +30%; PvE damage +3% |

- ⬜ The Doombringer and Soul Hound classes have been changed in the same way
- ⬜ New skills related to survivability have been added

| Skill grade | Skill name | Effect |
|---|---|---|
| Enhanced | Force Unleashed | Ultimate-type skill; Max HP +6,000 and instantly recovers HP.; P./ M. Def. +5,000; Debuff/ Anomaly Resistance +30%; All Skill Evasion +20%; Speed +30; Max Speed +20; Received P. Skill Critical Damage -20% |
| Superior | Ruse | Manual use; Moves away from the target and applies Relocation.; Automatic use; Moves away from the target affected by the Rush skill and applies Relocation.; Relocation; Trigger rate: 50%, duration: 3 sec.; Skill range +100; PvP damage +5%; Cooldown: 45 sec. |

- ⬜ The effect of Relocation is as follows:

| Effect |
|---|
| Skill range +100; PvP damage +5% |

- ⬜ The Heroic skills have been improved, and Legendary skills have been added

| Legendary Archer | Legendary Archer: Master |
|---|---|
| Max HP +10%; P. Atk. +20%; P. Skill Critical Rate +30%; P. Skill Critical Damage +30%; Received P. Skill Critical Rate -15%; Received P. Skill Critical Damage -15%; PvE damage +10%; Melee Weapon Resistance +10%; When using an attack skill, triggers Carpet Bombing and applies Tactical Error.; Carpet Bombing (duration: 4 sec.); Trigger rate: 10%, trigger cooldown: 4 sec.; If the target is affected by Cunning Method, its effect activates immediately.; Attacks the target and nearby enemies. Power 15,000.; Bow Resistance -15%; In PvP: attacks up to 16 targets.; In PvE: attacks up to 16 targets.; Tactical Error (duration: 4 sec.); Trigger rate: 3%, trigger cooldown: 1 sec. (fixed); Has a 30% chance to remove special upper/ lower armor effects.; Trigger rate of special upper/ lower armor effects -25%; Skill range -100; Special upper/ lower armor effects; Frozen Blessing; Electric Defense; Flame Shield; Protection: Damage Limit/ Protection: Critical Damage/ Protection: Barrier; In PvP: attacks up to 16 targets.; In PvE: attacks up to 16 targets. | Max HP +20%; P. Atk. +30%; P. Skill Critical Rate +40%; P. Skill Critical Damage +40%; Received P. Skill Critical Rate -20%; Received P. Skill Critical Damage -20%; PvE damage +20%; Melee Weapon Resistance +10%; Disarm Resistance +10%; When using an attack skill, triggers Carpet Bombing and applies Tactical Error.; Carpet Bombing (duration: 4 sec.); Trigger rate: 20%, trigger cooldown: 4 sec.; If the target is affected by Cunning Method, its effect activates immediately.; Attacks the target and nearby enemies. Power 20,000.; Bow Resistance -30%; In PvP: attacks up to 16 targets.; In PvE: attacks up to 16 targets.; Tactical Error (duration: 4 sec.); Trigger rate: 6%, trigger cooldown: 1 sec. (fixed); Has a 60% chance to remove special upper/ lower armor effects.; Trigger rate of special upper/ lower armor effects -50%; Skill range -200; Special upper/ lower armor effects; Frozen Blessing; Electric Defense; Flame Shield; Protection: Damage Limit/ Protection: Critical Damage/ Protection: Barrier; In PvP: attacks up to 16 targets.; In PvE: attacks up to 16 targets. |

- ⬜ The special upper/ lower armor effects are as follows:

| Item | Special effect (maximum level) |
|---|---|
| Gaiters of Protection | Protection: Damage Limit; Received damage limit: 2,000. |
| Leather Leggings of Protection | Protection: Critical Damage; All received Critical Rate -45%; All received Critical Damage -45% |
| Stockings of Protection | Protection: Barrier; Protective Barrier HP: 30,000; Disappears when all HP is depleted. |
| Ice Crystal Breastplate | Frozen Blessing; Reflects 20% of damage. |
| Leather Armor of Lightning | Electric Defense; P. Def. +1,500; M. Def. +1,500 |
| Flaming Tunic | Flame Shield; Protective Barrier HP: 4,500; Disappears when all HP is depleted. |

- ⬜ New passive skills have been added

| Skill grade | Skill name | Effect (maximum level) |
|---|---|---|
| Common | Expert Bow Mastery | When using a bow; P. Atk. +3,000; Atk. Spd. +15%; Attack range +200 |
| Common | Expert Armor Mastery | Effect when wearing light armor; Max HP +3,000; P./ M. Def. +1,500; P. Evasion +20 |
| Common | Enhanced Critical Shot | Effect when using a bow; P. Atk. +600; When using an attack skill, applies one of the following buffs to the caster.; Enhanced Critical Shot - Chance; Trigger rate: 5%, duration: 5 sec.; P. Skill Critical Rate +8%; Enhanced Critical Shot - Power; Trigger rate: 5%, duration: 5 sec.; P. Skill Critical Damage +4% |
| Common | Smart Aiming | Effect when using a bow; P. Atk. +400; Using Cunning Shot applies Target Found.; Target Found (trigger rate: 1%, duration: 4 sec.) to the selected enemy.; Trigger cooldown: 10 sec.; If the selected target is a player, Guardian or servitor, Rush skills become unavailable.; If the selected target is an NPC or monster, P. Def. -10%; (excluding bosses) |
| Enhanced | Kamael Supremacy | Max HP +2,000; P. Atk. +1,000; P./ M. Def. +1,000 |
| Superior | Kamael Carnage | P. Atk. +100; PvE damage +10%; Applies an effect based on combat power.; Combat power 0-999; PvE damage +1%; P. Skill Power +3%; Combat power 1,000-1,499; PvE damage +3%; P. Skill Power +4%; Combat power 1,500-1,999; PvE damage +5%; P. Skill Power +5%; Combat power 2,000-2,499; PvE damage +7%; P. Skill Power +6%; Combat power 2,500 or higher; PvE damage +9%; P. Skill Power +7% |
| Rare | Kamael Domination | P. Atk. +20%; Hold Atk. Rate +40%; Pull Atk. Rate +30%; Knockback/ Knockdown Atk. Rate +20% |

- ⬜ Kamael Carnage replaces the existing Agile Body skill
- ⬜ The passive skills listed below have been improved

| Skill grade | Skill name | Effect (maximum level) |
|---|---|---|
| Superior | Light Master | Max HP +2%; P. Atk. +400; Has a certain chance to absorb a Light Soul.; On a basic attack: 7%; When using a skill: 7%; When damage is taken: 7%; On evasion: 7%; When 100 Light Souls have been absorbed, activates Shining Transformation (duration: 30 sec.).; Basic effect; Max HP +20% and instantly recovers HP.; P. Atk. +800; P./ M. Def. +10%; All Critical Damage +200; Received P. Skill Critical Rate -20%; Received P. Skill Critical Damage -10%; Recovers 40 HP every 0.67 sec.; Recovers 2 MP every 0.67 sec.; Special effect; Summons a Kamael weapon that attacks at long range.; Cunning Shot  Light Cross; Cunning Throw  Light Suppression; Cunning Arrow  Light Unity |
| Superior | Shadow Master | Max HP +2%; P. Atk. +600; Has a certain chance to absorb a Dark Soul.; On a basic attack: 7%; When using a skill: 7%; When damage is taken: 7%; On evasion: 7%; When 100 Dark Souls have been absorbed, activates Shadow Transformation (duration: 30 sec.).; Basic effect; P. Atk. +800; Speed +20; All Critical Damage +200; All Skill Power +5%; Bow damage bonus +5%; Hold/ Pull/ Knockback/ Knockdown Atk. Rate +10%; Using an attack skill deals an additional attack to a single target.; Trigger cooldown: 1 sec. (fixed); Special effect; Summons a Kamael weapon that attacks at close range.; Cunning Shot  Dark Cross; Cunning Throw  Dark Suppression; Cunning Arrow  Dark Unity |

- ⬜ Kamael Weapon Summon is canceled upon reconnecting, selecting a character, entering or leaving a hunting zone, moving to a world server or returning to the main server
- ⬜ The effects of Light / Shadow Transformation Lv. 2, which are buffs of Light Master / Shadow Master Lv. 2, have been improved

| Skill name | Effect |
|---|---|
| Shining Transformation Lv. 2 | Has a certain chance to absorb a Light Soul.; On a basic attack: 7%; When using an attack skill: 7%; When damage is taken: 7%; On evasion: 7%; When 100 Light Souls have been absorbed, activates Shining Transformation (duration: 30 sec.).; Basic effect; Max HP +20%; P. Atk. +800; P./ M. Def. +10%; All Critical Damage +200; Received P. Skill Critical Rate -20%; Received P. Skill Critical Damage -10%; Recovers 40 HP every 0.67 sec.; Recovers 2 MP every 0.67 sec.; Special effect; Summons a Kamael weapon that attacks at long range.; Cunning Shot  Light Cross; Cunning Throw  Light Suppression; Cunning Arrow  Light Unity |
| Shadow Transformation Lv. 2 | Has a certain chance to absorb a Dark Soul.; On a basic attack: 7%; When using an attack skill: 7%; When damage is taken: 7%; On evasion: 7%; When 100 Dark Souls have been absorbed, activates Shadow Transformation (duration: 30 sec.).; Basic effect; P. Atk. +800; Speed +20; All Critical Damage +200; All Skill Power +5%; Bow damage bonus +5%; Hold/ Pull/ Knockback/ Knockdown Atk. Rate +10%; Using an attack skill deals an additional attack to a single target.; Trigger cooldown: 1 sec. (fixed); Special effect; Summons a Kamael weapon that attacks at close range.; Cunning Shot  Dark Cross; Cunning Throw  Dark Suppression; Cunning Arrow  Dark Unity |

- ⬜ Weapons summoned during Shining / Shadow Transformation now remain summoned when the character moves to another zone or server, etc.
- ⬜ The following Trickster skills can be enchanted:

| Skill grade | Skill name | Enchantment |
|---|---|---|
| Enhanced | Expert Sense | Enchantment +1; P. Atk. +5%; P. Atk. +2000; PvE damage +10%; <Skill enhancement>; Cunning Arrow to Cunning Arrow: Sense; Increases the number of targets.; Has a certain chance to trigger an additional attack.; <Enchantment effect>; Increases P. Atk.; Adds a PvE damage bonus.; Decreases the required amount of Spirit Ore.; Enchantment +2; P. Atk. +5%; P. Atk. +3000; PvE damage +20%; AoE Skill Damage +5%; <Skill enhancement>; Cunning Arrow to Cunning Arrow: Sense; Increases the number of targets.; Has a certain chance to trigger an additional attack.; <Enchantment effect>; Increases P. Atk.; Increases the PvE damage bonus.; Adds AoE Skill Damage.; Decreases the required amount of Spirit Ore.; Enchantment +3; P. Atk. +5%; P. Atk. +4000; PvE damage +30%; AoE Skill Damage +10%; <Skill enhancement>; Cunning Arrow to Cunning Arrow: Sense; Increases the number of targets.; Has a certain chance to trigger an additional attack.; <Enchantment effect>; Increases P. Atk.; Increases the PvE damage bonus.; Increases AoE Skill Damage.; Decreases the required amount of Spirit Ore. |
| Superior | Kamael Carnage | Enchantment +1; Additional effects based on DEX.; <DEX: 65-74>; When using a bow, P. Atk. +7%; <DEX: 75-84>; When using a bow, P. Atk. +13%; Hold/ Fear Atk. Rate +12%; <DEX: 85 or higher>; When using a bow, P. Atk. +23%; Hold/ Fear Atk. Rate +12%; All received Skill Critical Rate -6%; All received Skill Critical Damage -6%; <Enchantment effect>; Enhances the effect based on DEX.; Enchantment +2; Additional effects based on DEX.; <DEX: 60-69>; When using a bow, P. Atk. +9%; <DEX: 70-79>; When using a bow, P. Atk. +16%; Hold/ Fear Atk. Rate +15%; <DEX: 80 or higher>; When using a bow, P. Atk. +26%; Hold/ Fear Atk. Rate +15%; All received Skill Critical Rate -7%; All received Skill Critical Damage -7%; <Enchantment effect>; Enhances the effect based on DEX.; Reduces the required stat thresholds.; Enchantment +3; Additional effects based on DEX.; <DEX: 55-64>; When using a bow, P. Atk. +11%; <DEX: 65-74>; When using a bow, P. Atk. +20%; Hold/ Fear Atk. Rate +20%; <DEX: 75 or higher>; When using a bow, P. Atk. +30%; All received Skill Critical Rate -8%; All received Skill Critical Damage -8%; Hold/ Fear Atk. Rate +20%; <Enchantment effect>; Enhances the effect based on DEX.; Reduces the required stat thresholds. |
| Rare | Cunning Arrest | Enchantment +1; Deals damage to the target and nearby enemies. Power 11700. Holds them for 3 sec.; The skill affects enemies one by one, starting from the nearest to the target.; Ignores Shield Defense.; Ignores 15% of the target's defense.; For 10 sec.: P. Atk. -1000; M. Atk. -1000; PvP: Attacks up to 4 targets.; PvE: Attacks up to 4 targets.; <Enchant effect>; Increases attack power.; Applies a debuff that decreases P./ M. Atk.; Decreases cooldown.; Enchantment +2; Deals damage to the target and nearby enemies. Power 12095. Holds them for 3 sec.; The skill affects enemies one by one, starting from the nearest to the target.; Ignores Shield Defense.; Ignores 15% of the target's defense.; For 10 sec.: P. Atk. -2000; M. Atk. -2000; PvP: Attacks up to 4 targets.; PvE: Attacks up to 4 targets.; <Enchant effect>; Increases attack power.; Applies a debuff that decreases P./ M. Atk.; Decreases cooldown.; Enchantment +3; Deals damage to the target and nearby enemies. Power 12491. Holds them for 3 sec.; The skill affects enemies one by one, starting from the nearest to the target.; Ignores Shield Defense.; Ignores 15% of the target's defense.; For 10 sec.: P. Atk. -3000; M. Atk. -3000; PvP: Attacks up to 4 targets.; PvE: Attacks up to 4 targets.; <Enchant effect>; Increases attack power.; Applies a debuff that decreases P./ M. Atk.; Decreases cooldown. |

- ⬜ The following skills have been removed. Items spent on learning them have been returned to the private warehouse

| Active skills | Passive skills |
|---|---|
| Twin Shot; Multishot; Mental Panic Shot; Ultimate Escape; Devious Shot; Crossbow; Sharp Aiming; Soul Stigma; Absorb Light Souls; Absorb Shadow Souls | Bow Mastery; Light Armor Mastery; Wind Rider; Critical Shot |

### Soul Hound, Doombringer and Trickster

- ⬜ The additional M. Skill Critical Rate effect has been improved
- ⬜ Affected skills: Through Strike, Flash Dash, Rapier Slash, Chain Lightning, Crescent Swing
- ⬜ Fixed an issue where coordinate sharing could be used during Soul Bind
- ⬜ The use of Overwhelming Force and Overwhelming Force: Master has been changed
- ⬜ The trigger cooldown of Overwhelming Force and Overwhelming Force: Master is now 14 sec.
- ⬜ Upon defeating a player, the duration refresh can trigger once. Refresh chance: 10% to 50%
- ⬜ The Effective Disarm skill now applies a debuff that decreases the target's Shock Resistance
- ⬜ To resolve an issue where the level of the Light Master and Shadow Master skills (Soul Hound class) could be reduced, the four skills listed below have been reset
- ⬜ As the skills have been reset, the items and SP spent on them have been returned to the private warehouse

| Skill name | Level | Items received (in the private warehouse) |
|---|---|---|
| Collect Light Souls | 1 | SP Scroll: 100 Sealed x1 |
| Collect Light Souls | 2 | Scroll: 1000 SP Sealed x8 |
| Collect Light Souls | 2 | Superior Spellbook Sealed x1 |
| Collect Shadow Souls | 1 | SP Scroll: 100 Sealed x1 |
| Collect Shadow Souls | 2 | Scroll: 1000 SP Sealed x8 |
| Collect Shadow Souls | 2 | Superior Spellbook Sealed x1 |
| Light Master | 2 | SP Scroll: 100 Sealed x1 |
| Light Master | 2 | Superior Spellbook Sealed x1 |
| Shadow Master | 2 | SP Scroll: 100 Sealed x1 |
| Shadow Master | 2 | Superior Spellbook Sealed x1 |

- ⬜ The descriptions of the Light Master and Shadow Master skills now include information on obtaining Light and Dark Souls
- ⬜ The Collect Light Souls and Collect Shadow Souls skills have been changed as follows:
- ⬜ Casting time decreased: 1.5 sec. to 1 sec.
- ⬜ The following text has been added to the description: <Skill with fixed cooldown>
- ⬜ Trickster transformation skills have been renamed as follows: Light Form to Shining Transformation, Dark Form to Shadow Transformation

### Soul Hound

- ⬜ Soul Hound's combat style has been changed
- ⬜ When using attack skills, there is a certain chance to trigger Sword Strike or Lightning

| Sword Strike | Lightning |
|---|---|
| Related skills: Through Strike, Crescent Swing, Rapier Slash; In PvP: decreases Paralysis Resistance and P./ M. Def.; In PvE: decreases P./ M. Def. | Related skills: Flash Dash, Chain Lightning; In PvP: inflicts Paralysis and decreases P./ M. Def.; In PvE: decreases P./ M. Def. |

- ⬜ Sword Strike and Lightning deal M. damage
- ⬜ Paralysis (Lightning) is not continuous and lasts for 3 sec.
- ⬜ The target takes damage even if Paralysis is not applied
- ⬜ While Shining Transformation or Shadow Transformation is active, the power is increased
- ⬜ Sword Strike and Lightning are treated as additional attacks
- ⬜ The effects of the transformation skills Shining Transformation and Shadow Transformation have been changed
- ⬜ When 100 Light Souls or Dark Souls are accumulated, the character transforms
- ⬜ Shining Transformation: Soul Hound has been replaced by Collect Light Souls
- ⬜ Shadow Transformation: Soul Hound has been replaced by Collect Shadow Souls

| Skill name | Description |
|---|---|
| Shining Transformation Lv. 1 | P. Atk. +300; Atk. Spd. +80; Speed +15; P. Def. +5%; M. Def. +5%; Increases the power of Sword Strike and Lightning. |
| Shining Transformation Lv. 2 | P. Atk. +800; Atk. Spd. +200; Speed +20; P. Def. +10%; M. Def. +10%; All Critical Damage +200; All received Skill Critical Rate -3%; All received Skill Critical Damage -3%; Max HP +10% (instantly recovers the increased HP); Recovers 40 HP every 0.67 sec.; Recovers 2 MP every 0.67 sec.; Increases the power of Sword Strike and Lightning. |
| Shadow Transformation Lv. 1 | P. Atk. +300; Atk. Spd. +80; Speed +15; All Skill Power +1%; Rapier damage bonus +2%; Increases the power of Sword Strike and Lightning. |
| Shadow Transformation Lv. 2 | P. Atk. +800; Atk. Spd. +200; Speed +20; All Critical Damage +200; Max HP +10% (instantly recovers the increased HP); All Skill Power +3%; Ancient Sword damage bonus +5%; Increases the power of Sword Strike and Lightning. |

- ⬜ Attack skills of the Soul Hound class have been changed as follows:

| Skill name | Effect |
|---|---|
| Through Strike | When the skill attacks a single target with a rapier, Sword Strike is triggered.; The skill is enhanced while the Soul Blade buff is active.; <Basic>; Range: 400, number of attacks: 1, number of targets: 1; Sword Strike trigger rate: 30%; <Enhanced>; Range: 400, number of attacks: 2, number of targets: 1; Sword Strike trigger rate: 30%; If the target is affected by Spirit Weakness, an additional attack is triggered with a 100% chance.; Replaces the existing Soul Slash skill. |
| Flash Dash | Using the skill to rush toward the target triggers Lightning Charge.; While the Soul Blade buff is active, the range and number of targets are increased.; <Basic>; Range: 500, number of attacks: 1, number of targets: 1; Lightning Charge trigger rate: 30%; <Enhanced>; Range: 700, number of attacks: 1, number of targets: 3; Lightning Charge trigger rate: 30%; If the target is affected by Spirit Weakness, an additional attack is triggered with a 100% chance.; Replaces the existing Soul Chase skill. |
| Crescent Swing | A rapier swing creates a crescent arc. Sword Strike is triggered after attacking nearby enemies.; While the Soul Blade buff is active, the number of attacks and targets is increased.; <Basic>; Range: 400, number of attacks: 1, up to 4 targets; Sword Strike trigger rate: 30%; <Enhanced>; Range: 400, number of attacks: 2, up to 6 targets; Sword Strike trigger rate: 30%; If the target is affected by Spirit Weakness, an additional attack is triggered with a 100% chance.; Requires an Improved Spellbook to learn. |
| Chain Lightning | Intertwined lightning deals continuous damage and triggers Lightning Charge.; While the Soul Blade buff is active, the Lightning Charge trigger rate and number of targets are increased.; <Basic>; Range: 400, number of attacks: 1, up to 6 targets; Lightning Charge trigger rate: 40%; <Enhanced>; Range: 400, number of attacks: 1, up to 6 targets; Lightning Charge trigger rate: 60%; If the target is affected by Spirit Weakness, an additional attack is triggered with a 100% chance.; Requires a Superior Spellbook to learn. |
| Rapier Slash | Slashes with a rapier in front of the caster, damaging nearby enemies. Triggers Sword Strike.; The number and power of attacks, as well as the attack area, vary depending on the enchantment level.; If the target is affected by Spirit Weakness, an additional attack and an additional Lightning Discharge are triggered with a 100% chance.; Replaces the existing Resonance Storm skill.; Requires a Rare Spellbook to learn. |
| Spirit Weakness | Reveals the enemy's weak points.; If the target is mutually hostile, allies can see the target's HP for a certain period of time.; Requires a Rare Spellbook to learn. |
| Leopold | Note!; Available while the following buff is active: Excess Charge.; Summons an ancient weapon that unleashes a powerful barrage.; Attacks twice, ignoring 25% of the target's P. Def. Power 18,000.; Deals M. damage twice. Power 420.; Applies Thunder Break to the attacked target for 10 sec. (Paralysis Resistance -30%).; Applies Soul Bind to the attacked target for 2 sec. (Return unavailable).; In PvP: attacks up to 20 targets.; In PvE: attacks up to 20 targets. |
| Leopold: Master | Note!; Available while the following buff is active: Excess Charge: Master.; Summons an ancient weapon that unleashes a powerful barrage.; Attacks twice, ignoring 25% of the target's P. Def. Power 23,000.; Deals M. damage twice. Power 480.; Applies Thunder Break to the attacked target for 10 sec. (Paralysis Resistance -40%).; In PvP, applies Soul Bind to the attacked target for 2 sec. (Return unavailable).; In PvP: attacks up to 20 targets.; In PvE: attacks up to 20 targets.; Using the skill activates the Lightning Wings effect. PvP damage +10%. For 8 sec., you can use Lightning of Judgment.; The power of the Lightning of Judgment skill depends on the combat power value.; Combat power 0-999: - When using the skill, there is a 10% chance to deal M. damage to up to 6 targets. Power 420.; Combat power 1000-1999: - When using the skill, there is a 10% chance to deal M. damage to up to 6 targets. Power 460.; Combat power 2,000 or higher: - When using the skill, there is a 10% chance to deal M. damage to up to 6 targets. Power 500. |
| Way Back | Quickly leaps backward without provoking attacks from nearby enemies.; Replaces the Blink skill. |

- ⬜ Buffs of the Soul Hound class have been changed as follows:

| Skill name | Effect |
|---|---|
| Excess Charge | <Basic effect>; P. Atk. +30%; All Skill Critical Rate +10%; All Skill Critical Damage +10%; All Skill Power +5%; Paralysis Atk. Rate +20%; Paralysis Resistance +20%; <Special effect>; While the buff is active, the Leopold skill can be used.; Requires Spellbook: Excess Charge to learn. |
| Excess Charge: Master | <Basic effect>; P. Atk. +40%; All Skill Critical Rate +20%; All Skill Critical Damage +30%; All Skill Power +10%; Paralysis Atk. Rate +40%; Paralysis Resistance +40%; <Special effect>; While the buff is active, the Leopold: Master skill can be used.; Requires Spellbook: Excess Charge: Master to learn. |
| Soul Reinforcement | A buff that increases Max HP and P. Atk.; Starting from Lv. 3, a PvE damage bonus is added.; Replaces the Lightning Barrier skill.; Requires Magic Tablets to learn. |
| Light Soul Connection | Increases the chance to obtain a Light Soul.; Requires an Improved Spellbook to learn. |
| Shadow Soul Connection | Increases the chance to obtain a Dark Soul.; Requires an Improved Spellbook to learn. |
| Fragarach | When damage is taken, summons the sword of light Fragarach and performs a counterthrust that deals damage based on a percentage of M. Atk.; Requires a Superior Spellbook to learn. |
| Soul Blade | Increases P. Atk., All Skill Critical Rate, All Skill Critical Damage and All Skill Power and enhances skills.; <Enhanced skills>; Through Strike, Flash Dash, Crescent Swing, Chain Lightning; Requires a Rare Spellbook to learn. |
| Resonance Shield | An absolutely impenetrable shield.; <Effect>; Max HP +5,000 (instant recovery); P./ M. Def. +5,000; Received damage from all skills -15%; Replaces the Soul Hound Shield skill.; Requires a Rare Spellbook to learn. |

- ⬜ Passive skills of the Soul Hound class have been changed as follows:

| Skill name | Changes |
|---|---|
| Rapier Mastery | The skill has been expanded to Lv. 15. |
| Soul Armor Mastery | A passive skill that increases P. Def., M. Def. and Max HP.; Replaces the existing Light Armor Mastery skill. |
| Kamael's Dignity | The Casting Spd. bonus has been removed. An effect that increases the range of basic attacks with a rapier/ Ancient Sword has been added. |
| Death Mark | A passive skill that applies a debuff to a single target on attack, increasing the Critical Damage received from all attacks. |
| Abyssal Power | A passive skill that increases P. Atk. and M. Atk. |
| Soul Link | The percentage of P. Atk. converted into M. Atk. has been changed. |
| Soul Chance | A passive skill that increases M. Skill Critical Rate. |
| Soul Disillusion | A passive skill that increases M. Atk. and M. Skill Critical Damage.; Requires an Improved Spellbook to learn. |
| Soul Hound's Training | A passive skill that increases P. Atk., Max HP/ MP and P. Def. |
| Lightning Mastery | A passive skill that increases M. Accuracy, All Skill Critical Rate, PvE damage, P. Def. and M. Def. |
| Extended Life | Can now be learned up to Lv. 5.; Requires a Superior Spellbook to learn. |
| Soul Master | Requires a Rare Spellbook to learn.; Handling enchantments becomes second nature.; Max MP +2,500; P. Atk. +1,000; M. Atk. +30%; Increases the maximum M. Skill Critical Rate. |

- ⬜ The skills listed below have been removed

| Removed skills |
|---|
| Soul Spark |
| Soul Piercing |
| Soul Strike |
| Soul Sense |
| Rapier Master |
| Expert Casting |
| Voice Bind |
| Shadow Bind |
| Lightning Squall |

- ⬜ All stat points of Soul Hound characters have been reset
- ⬜ The existing Soul Steal skill has been replaced by Soul Defense

| Skill name | Level | Learning level | Effect |
|---|---|---|---|
| Soul Defense | 1 | 55 | P. Def. +100 |
| Soul Defense | 2 | 70 | P. Def. +200 |
| Soul Defense | 3 | 80 | P. Def. +500 |

- ⬜ The current Soul Steal learning level is retained

### Doombringer

- ⬜ New combat properties have been added to the Doombringer class

| Additional damage to protective barriers | Additional damage to targets with a damage cap |
|---|---|
| Related skills: Ultimate Soul Smash, Force Soul Smash, Perfect Soul Impulse, Force Soul Impulse; Deals additional damage to the target's protective barrier. | Related skills: Overwhelming Power, Overwhelming Power: Master; Adds extra damage against the target's damage cap effect based on combat power. |

- ⬜ The Absorb Light Souls and Absorb Shadow Souls skills have been improved
- ⬜ Find Light Souls and Find Dark Souls have been renamed Light Soul Connection and Shadow Soul Connection respectively
- ⬜ To prevent damage loss, Light Soul Connection and Shadow Soul Connection have become buffs
- ⬜ The Doombringer and Soul Hound classes have been made more similar

| Skill name | Changes |
|---|---|
| Light Soul Connection; Shadow Soul Connection | While the buff is active, the trigger rate of soul-absorbing skills when attacking increases by 30%. |

- ⬜ The Light / Dark Form skills have been improved
- ⬜ Light / Dark Form has been renamed Light / Shadow Transformation
- ⬜ The Soul Smash and Soul Impulse skills now gain the following effect while a transformation is active: Additional damage to protective barriers

| Skill name | Description |
|---|---|
| Shining Transformation Lv. 1 | P. Atk. +300; Atk. Spd. +80; Speed +15; P. Def. +5%; M. Def. +5%; When using Soul Smash and Soul Impulse, there is a 50% chance to trigger an additional attack. |
| Shining Transformation Lv. 2 | P. Atk. +800; Atk. Spd. +200; P. Def.; Speed +20; P. Def. +10%; All Critical Damage +200; All received Skill Critical Rate -3%; All received Skill Critical Damage -3%; Max HP +10% (instantly recovers the increased HP); Recovers 40 HP every 0.67 sec.; Recovers 2 MP every 0.67 sec.; When using Soul Smash and Soul Impulse, there is a 50% chance to trigger an additional attack.; Upgrades the following skills to their Perfect versions: Soul Smash and Soul Impulse; Additional damage to protective barriers +30% |
| Shadow Transformation Lv. 1 | P. Atk. +300; Atk. Spd. +80; Speed +15; All Skill Power +1%; Ancient Sword damage bonus +2%; When using Soul Smash and Soul Impulse, there is a 50% chance to trigger an additional attack. |
| Shadow Transformation Lv. 2 | P. Atk. +800; Atk. Spd. +200; Speed +20; All Critical Damage +200; Max HP +10% (instantly recovers the increased HP); All Skill Power +3%; Ancient Sword damage bonus +5%; Upgrades the following skills to their Perfect versions: Soul Smash and Soul Impulse; Additional damage to protective barriers +30% |

- ⬜ The learning levels of Light Master / Shadow Master have been changed

| Skill name | Level | Changes |
|---|---|---|
| Light Master / Shadow Master | 1 | Learning level: 50 to 20 |
| Light Master / Shadow Master | 2 | Learning level: 76 to 40 |

- ⬜ Attack skills of the Doombringer class have been changed as follows:

| Skill name | Effect |
|---|---|
| Soul Smash | The total number of levels has been increased from 15 to 23.; Adena spent on learning the existing Lv. 8-15 has been placed in the characters' private warehouses.; Adena is now required starting from Lv. 19.; Lv. 1-15; Range: 250, number of attacks: 1; Ignores Shield Defense. Ignores 10% of the target's defense.; Lv. 16-23: Range: 250, number of attacks: 2; Ignores Shield Defense. Ignores 15% of the target's defense.; <Perfect skill>; Additional damage to protective barriers +30%; <Force / Force: Master skill>; Additional damage to protective barriers +50%; Power increased. |
| Soul Impulse | The total number of levels has been increased from 12 to 20.; Adena spent on learning the existing Lv. 6-12 has been placed in the characters' private warehouses.; Adena is now required starting from Lv. 16.; Learning Lv. 13 requires an Improved Spellbook and unlocks skill enchantment.; Cooldown changed to 7 sec.; Power has been increased at every skill level.; Lv. 1-12; Range: 250, number of attacks: 1; Ignores Shield Defense. Ignores 10% of the target's defense.; Lv. 13-20 (can be enchanted): Range: 250, number of attacks: 2; Ignores Shield Defense. Ignores 15% of the target's defense.; Enchantment effect; Increases power.; Increases Defense Ignore.; Decreases casting time.; Decreases cooldown.; <Perfect skill>; Additional damage to protective barriers +30%; <Force / Force: Master skill>; Additional damage to protective barriers +50%; Power increased. |
| Enuma Elish | The number of levels has been increased to 11.; Basic effect; Increases power at every skill level.; Casting time decreased: 1.92 to 1.5; Range: 40 to 250; Ignores 15% of the target's defense.; While the Soul Weapon buff is active, the skill is enhanced to Soul Enuma Elish.; <Enhancement effect>; Increases power.; Number of attacks: 1 to 2; Increases the number of targets.; Increases Defense Ignore.; Adds a debuff that decreases Shock Resistance. |
| Enhanced Furious Rush to Soul Rush | Renamed Soul Rush.; Basic effect; Power has been added at every skill level. |
| Rush Impact | The number of levels has been increased from 6 to 10.; Adena is required to learn the added levels.; Item consumption; Spirit Ore consumption added (1 pc.).; Basic effect; Increases the Shock Atk. Rate.; Cooldown changed to 3 sec.; PvP debuff; An effect that interrupts skills being cast has been added.; Note!; On hit, decreases the character's HP Drain and HP.; to On hit, decreases the character's MP Drain and MP.; While the Powerful Rush buff is active, Rush Impact is enhanced to Soul Rush Impact.; <Enchantment effect>; Increases power.; Increases Defense Ignore.; Increases the number of targets.; Reduces the minimum movement distance requirement.; Reduces the MP penalty. |
| Soul Mark | The number of levels has been increased to 10.; Power has been increased at every skill level.; Enchantment effects have been improved.; Basic effect; Single-target attack to AoE attack; Range: 150 to 400; Defense Ignore: 10% to 15%; PvP debuff (maximum level); Added: HP Drain -30%; MP Drain -95% to -30%; Added: All Skill Power -10%; Removed: M. Skill Power -29%; PvE debuff; Added: P. Def. -30%; Enchantment effect; Increases the number of attacks.; Increases power.; Increases Defense Ignore.; Increases the number of targets.; Enhances the PvP debuff. |
| Disarm; Effective Disarm | Disarm skills have been changed as follows: Item consumption; Spirit Ore consumption added (3 pcs.).; Basic effect; Duration: 3 sec. to 2 sec.; The enchanted version of Disarm has been changed as follows: Item consumption; Spirit Ore consumption added (3 pcs.).; Basic effect; Duration: 3 sec. to 2 sec.; Power has been added at every skill level. |
| Soul Prison | A new Pull skill has been added.; Requires a Rare Spellbook to learn.; Skill range: 700; Cooldown: 1 min.; PvP effect; Attacks a single target once and pulls it.; PvP debuff; Fixed Speed 100; Rush skills cannot be used.; Duration: 5 sec.; PvE effect; Attacks up to 6 targets twice and pulls them.; <Force skill>; Increases power.; Increases Pull Atk. Rate.; Fixed Speed: 100 to 30; Added: Received Healing -75%; Increases the number of targets in PvE.; <Force: Master skill>; Increases power.; Increases Pull Atk. Rate.; Fixed Speed: 100 to 30; Added: Received Healing -100%; Increases the number of targets in PvE.; Adds an effect that blocks buffs received from other players. |

- ⬜ Buffs of the Doombringer class have been changed as follows:

| Skill name | Effect |
|---|---|
| Overwhelming Power | Basic effect; P. Atk. +30% to +35%; Max HP and Recovery +10% to +20%; Added: Shock Atk. Rate +20%; Added: Pull Atk. Rate +20%; New effects; Deals additional damage equal to 30% of combat power on top of the damage cap.; P. Atk. +300; Transformation activation method changed; Using the skill activates Overwhelming Force. to Attacking has a 2% chance to activate Overwhelming Force.; Overwhelming Force; Removed: Shock Atk. Rate +20%.; Removed: Received Damage +10%; Using Force Soul Smash or Force Soul Impulse triggers an additional attack.; Changes to Force skills; Force Soul Smash; Force Soul Impulse; Force Soul Prison |
| Overwhelming Power: Master | A new Legendary skill has been added.; Requires Spellbook: Overwhelming Power: Master to learn.; Item consumption; Spirit Ore consumption added (60 pcs.).; Basic effect; Max HP +30% (instantly recovers the increased HP); P. Atk. +40%; P. Atk. +500; Atk. Spd. +30%; P. Skill Critical Rate +35%; P. Skill Critical Damage +35%; P. Skill Power +15%; Shock Atk. Rate +25%; Pull Atk. Rate +25%; Overwhelming Force: Master; P. Skill Critical Rate +20%; P. Skill Critical Damage +20%; Speed +20; Duration: 13 sec.; Defeating a player has a 10% chance to refresh the duration.; Using Force Soul Smash or Force Soul Impulse triggers an additional attack.; Changes to Force skills; Force Soul Smash; Force Soul Impulse; Force Soul Prison |
| Soul Roar | Item consumption; Spirit Ore consumption added (15 pcs.).; Basic effect (maximum level); Added: P. Def. +300; Added: M. Def. +300 |
| Powerful Rush | Changed from a passive skill to a buff.; Absorbs the Increase Power skill when learned.; Item consumption; Spirit Ore consumption added (80 pcs.).; Basic effect; P. Atk. +40%; PvE damage +17%; Speed +10; Duration: 20 min.; <Skill enhancement>; Rush to Soul Rush; Rush Impact to Soul Rush Impact |
| Kamael Symbol | The existing Enlightenment skill has been replaced by Kamael Symbol.; Item consumption; Spirit Ore consumption added (15 pcs.).; Basic effect; P. Skill Critical Rate +5%; P. Skill Power +10%; P. Skill Damage Bonus +5%; PvE damage +3%; Cooldown: 2 min. 30 sec.; Duration: 30 min. |
| Soul Weapon | A new Rare skill has been added.; Requires a Rare Spellbook to learn.; Item consumption; Spirit Ore consumption added (100 pcs.).; Basic effect; P. Atk. +20%; P. Skill Critical Rate +10%; Ancient Sword damage bonus +10%; PvE damage +5%; Duration: 20 min.; <Skill enhancement>; Enuma Elish to Soul Enuma Elish |
| Soul Guard | The number of levels has been increased from 15 to 23.; It is now an Ultimate-type skill.; The Rare skill level has been changed from Lv. 3 to Lv. 5.; If a skill of the corresponding level has already been learned, it will be replaced according to the following rules: Lv. 1 to Lv. 3; Lv. 2 to Lv. 4; Lv. 3 to Lv. 5; Item consumption; Spirit Ore consumption added (30 pcs.).; Basic effect (maximum level); Removed: Ranged Weapon Resistance; P. Def. +25% to +30%; Added: P. Def. +3,000; M. Def. +100% to +30%; Added: M. Def. +3,000; Added: All received Skill Critical Damage -10%; Added: Debuff/ Anomaly Resistance +30%; Cooldown: 5 min. to 2 min. 30 sec.; Duration: 1 min. to 30 sec. |

- ⬜ Passive skills of the Doombringer class have been changed as follows:

| Skill name | Effect |
|---|---|
| Soul Abilities | Renamed Soul Abilities.; Increased the chance to inflict Shock when using Soul Impulse.; Now increases defense and Anomaly Atk. Rate. |
| Ancient Sword Mastery | The skill has been expanded from Lv. 10 to Lv. 15.; The existing attack range bonus has been moved to the Kamael's Dignity skill.; P. Accuracy has been added.; P. Atk. has been increased. |
| Heavy Armor Mastery | The skill has been expanded from Lv. 10 to Lv. 15.; Learning the new levels increases Max HP, P. Def. and M. Def. |
| Death Pain | An effect that increases attack efficiency has been added.; The debuff duration has been changed to 8 sec.; The effect that decreased Ancient Sword Resistance has been removed from the debuff. |

- ⬜ Some skills have been removed

| Skill name |
|---|
| Amazing Soul Smash Mastery |
| Light Armor Mastery |
| Courage |

- ⬜ Magic Tablet Sealed spent on learning Amazing Soul Smash Mastery have been placed in the private warehouse
- ⬜ Adena spent on learning Light Armor Mastery has been placed in the private warehouse
- ⬜ Weapon requirements for applicable skills have been changed: Ancient Sword and Two-handed Sword to Ancient Sword
- ⬜ In the Assassin's Constraint skill, the skill that enables the Imprisonment effect has been changed. Rush Impact to Soul Mark
- ⬜ The following skills have been added to the list of buffs canceled by Dark Disruption of the Shillien Saint class:
- ⬜ Overwhelming Force, Overwhelming Force: Master (canceled with a certain chance)
- ⬜ The Soul Guard skill has been removed from the list of buffs canceled by Absolute Dispel
- ✅ Fixed an issue where the visual effect was not displayed when using Soul Mark +3 *(client)*
- ⬜ Fixed an incorrect duration for the following effects: Soul Guard, Soul Roar, Increase Power

### Archers

- ⬜ The Triple Shot skill has become passive and has been renamed

| Skill name | Learning level | Grade | Effect |
|---|---|---|---|
| Trinity | 76 | Enhanced | Grants the power of balance.; P. Atk. +5%; P. Def. +500; M. Def. +500; P. Skill Critical Rate +10%; PvE damage +10% |

- ⬜ The effectiveness of Lethal Shot has been improved for Sagittarius, Moonlight Sentinel and Ghost Sentinel

| Skill name | Before | After |
|---|---|---|
| Lethal Shot | Casting time: 2 sec.; Cooldown: 1.5 sec. | Casting time: 1.5 sec.; Cooldown: 1 sec.; MP consumption decreased. |
| Lethal Shot: Reinforcement | Casting time: 2 sec.; Cooldown: 1.5 sec. | Name changed: Legendary Lethal Shot to Lethal Shot: Reinforcement; Casting time: 1.5 sec.; Cooldown: 1 sec.; Power increased. |

- ⬜ The Holding Shot skill has become passive and has been renamed

| Skill name | Learning level | Effect |
|---|---|---|
| Aiming Practice | 76 | Max HP +500; Max MP +500; P. Accuracy +10; P. Skill Critical Rate +2%; AoE Skill Damage +1% |

- ⬜ The Thorn Shot skill has become an AoE skill and has been renamed

| Skill name | Learning level | Effect |
|---|---|---|
| Gust Shot | 76 | Range: 700; Casting time: 1.5 sec.; Cooldown: 20 sec.; Target: area; Ignores 10% of the target's defense.; In PvP: attacks up to 3 targets.; In PvE: attacks up to 3 targets.; The Target Lock buff can change it to a single-target attack. |
| Gust Piercing | 76 | Range: 700; Casting time: 2.5 sec.; Cooldown: 20 sec.; Attacks a single target.; Attacks twice.; Ignores 10% of the target's defense.; The target type is changed to single target by the Target Lock effect. |

- ⬜ The effects of the following skills have been changed

### Common skills

| Skill name | Before | After |
|---|---|---|
| Double Shot | Maximum skill level: 55 | Maximum skill level: 60 |
| True Aim | Maximum skill level: 3; Spirit Ore consumption: 6 pcs.; Hold Atk. Rate +15%; Max HP +1,000; Suppression Atk. Rate +15% | Maximum skill level: 2; Spirit Ore consumption: 200 pcs.; Hold Atk. Rate +20%; Max HP +2,000; Suppression Atk. Rate +15%; Added: P. Skill Power +2%; Added: Pull Atk. Rate +10%; Added: PvE damage +15%; Added: Lethal Shot to Lethal Shot: Reinforcement skill enhancement |
| Binding Shot | Maximum skill level: 8; MP Consumption: 83; On attack, inflicts Hold on the target.; Anomaly: Hold; Trigger cooldown: 10 sec.; Duration: 5 sec. | Lv. 1; MP Consumption: 72; Consumes 30 Spirit Ore.; Casting time: 2 sec.; Duration: 20 min.; P. Atk. +500; P. Skill Power +2%; Hold Atk. Rate +20%; Pull Atk. Rate +10%; Attacking the selected target inflicts Hold.; Hold; Trigger cooldown has been fixed.; Trigger cooldown: 15 sec.; Duration: 3 sec.; Lv. 2; MP Consumption: 80; Consumes 80 Spirit Ore.; Casting time: 2 sec.; Duration: 20 min.; P. Atk. +1,000; P. Skill Power +3%; Hold Atk. Rate +20%; Pull Atk. Rate +10%; Attacking the selected target inflicts Hold.; Hold; Trigger cooldown has been fixed.; Trigger cooldown: 15 sec.; Duration: 3 sec. |
| Hamstring Shot | Spirit Ore consumption: 0 pcs.; Fires an arrow that cripples the enemy.; Attacks the target. Power 10,500.; Anomaly: Speed -30; Trigger cooldown: 10 sec. | Spirit Ore consumption: 30 pcs.; Fires an arrow that cripples the enemy.; Anomaly: Hold; Trigger cooldown: 20 sec.; Duration: 3 sec. |
| Spiral Shot | Maximum skill level: 8; Spirit Ore consumption: 1 pc.; Casting time: 2 sec.; Number of attacks: 1; Ignores 5% of the target's defense.; In PvP: up to 8 targets.; In PvE: up to 8 targets. | Maximum skill level: 10; Spirit Ore consumption: 3 pcs.; Casting time: 1.5 sec.; Number of attacks: 2; Ignores 8% of the target's defense.; Gust debuff; In PvP: up to 8 targets.; In PvE: up to 8 targets. |
| Spiral Piercing | Maximum skill level: 8; Spirit Ore consumption: 1 pc.; Casting time: 2.5 sec. | Maximum skill level: 10; Spirit Ore consumption: 3 pcs.; Power changed.; Added: Hold effect; Defense Ignore increased. |
| Dexterous Body: Archer | When using a bow, P. Atk. +10%; P. Def. +100; M. Def. +100; All received Skill Critical Rate -5%; All received Skill Critical Damage -5%; PvE damage +10%; Grants additional effects based on DEX.; <DEX 55-64>; P. Atk. +3%; PvE damage +5%; <DEX 65-74>; P. Atk. +6%; PvE damage +10%; <DEX 75 or higher>; P. Atk. +10%; PvE damage +15% | When using a bow, P. Atk. +10%; P. Def. +100; M. Def. +100; All received Skill Critical Rate -5%; All received Skill Critical Damage -5%; PvE damage +10%; Grants additional effects based on DEX.; <DEX 55-64>; P. Atk. +3%; PvE damage +5%; <DEX 65-74>; P. Atk. +6%; PvE damage +10%; <DEX 75 or higher>; P. Atk. +10%; PvE damage +15% |
| Wind Rider | Changes; Skill name: Fast Run to Wind Walker; Skill type: active to passive | Changes; Skill name: Fast Run to Wind Walker; Skill type: active to passive |
| Archer's Weapon Mastery | Changes; Maximum skill level: 13 to 19; Maximum learning level: 90 to 95 | Changes; Maximum skill level: 13 to 19; Maximum learning level: 90 to 95 |
| Archer's Armor Mastery | Changes; Maximum skill level: 18 to 20; Maximum learning level: 93 to 95 | Changes; Maximum skill level: 18 to 20; Maximum learning level: 93 to 95 |
| Mega-impulse | Changes; Explosion damage increased.; Fire Mark, Water Mark and Storm Mark duration: 3 sec. to 5 sec. | Changes; Explosion damage increased.; Fire Mark, Water Mark and Storm Mark duration: 3 sec. to 5 sec. |
| Vortex Shot | Added; Spirit Ore consumption: 1 pc.; Ignores 5% of the target's defense | Added; Spirit Ore consumption: 1 pc.; Ignores 5% of the target's defense |

### Sagittarius

| Skill name | Changes | Changes |
|---|---|---|
| Legendary Shot | Changes; Sniper Focus duration: 13 sec. to 10 sec.; While active, using an attack skill penetrates the target's Skill Evasion.; Special effect; Charges Arrow Focus.; Applies the enhanced Critical Rate boost Arrow Focus for 5 sec.; Critical Rate multiplier x2.3; Removed; P. Skill Power +10%; Max HP -30% | Changes; Sniper Focus duration: 13 sec. to 10 sec.; While active, using an attack skill penetrates the target's Skill Evasion.; Special effect; Charges Arrow Focus.; Applies the enhanced Critical Rate boost Arrow Focus for 5 sec.; Critical Rate multiplier x2.3; Removed; P. Skill Power +10%; Max HP -30% |
| Legendary Archer | Max HP +10%; P. Atk. +25%; P. Skill Critical Rate +20%; P. Skill Critical Damage +20%; P. Skill Critical Damage +20; P. Skill Power +2%; PvE damage +5%; Received P. Skill Critical Rate -2%; Melee Weapon Resistance +10%; Using Lethal Shot triggers an additional attack.; Trigger rate: 50% | Max HP +10%; P. Atk. +25%; P. Skill Critical Rate +20%; P. Skill Critical Damage +20%; P. Skill Critical Damage +20; P. Skill Power +2%; PvE damage +5%; Received P. Skill Critical Rate -2%; Melee Weapon Resistance +10%; Using Lethal Shot triggers an additional attack.; Trigger rate: 50% |
| Legendary Archer: Master | Max HP +20%; P. Atk. +30%; P. Def. +3,000; P. Skill Critical Rate +20%; P. Skill Critical Damage +20%; P. Skill Critical Damage +20; P. Skill Power +5%; PvE damage +10%; Received P. Skill Critical Rate -2%; Melee Weapon Resistance +10%; Pull Atk. Rate +20%; Using Lethal Shot triggers a powerful additional attack.; Trigger rate: 50% | Max HP +20%; P. Atk. +30%; P. Def. +3,000; P. Skill Critical Rate +20%; P. Skill Critical Damage +20%; P. Skill Critical Damage +20; P. Skill Power +5%; PvE damage +10%; Received P. Skill Critical Rate -2%; Melee Weapon Resistance +10%; Pull Atk. Rate +20%; Using Lethal Shot triggers a powerful additional attack.; Trigger rate: 50% |
| Target Lock | Changes; Attack range +500 to +300; P. Atk. +300 to +500; Removed; When using a bow, P. Atk. +10%; When used, the effect can be active together with Ultimate Evasion.; Received Damage +10%; Special effect; Arrow Rain to Piercing; Added; Special effect; Gust Shot to Gust Piercing | Changes; Attack range +500 to +300; P. Atk. +300 to +500; Removed; When using a bow, P. Atk. +10%; When used, the effect can be active together with Ultimate Evasion.; Received Damage +10%; Special effect; Arrow Rain to Piercing; Added; Special effect; Gust Shot to Gust Piercing |
| Flame Arrow Rain | Changes; Maximum skill level: 2 to 7; Maximum learning level: 89 to 95; Spirit Ore consumption at +0 enchantment: 0 to 5 pcs.; Casting time: 2 sec. to 1.5 sec.; Enchantment effect; The number of targets has been increased.; Removed; Fire debuff; Added; Consumes Spirit Ore with a chance based on the enchantment level. | Changes; Maximum skill level: 2 to 7; Maximum learning level: 89 to 95; Spirit Ore consumption at +0 enchantment: 0 to 5 pcs.; Casting time: 2 sec. to 1.5 sec.; Enchantment effect; The number of targets has been increased.; Removed; Fire debuff; Added; Consumes Spirit Ore with a chance based on the enchantment level. |
| Flame Piercing | Changes; Maximum skill level: 2 to 7; Maximum learning level: 90 to 95; Casting time: 2.5 sec. to 2 sec.; Enchantment effect; Fire Mark duration: 3 sec. to 5 sec.; Added; Spirit Ore consumption: 5 pcs.; Consumes Spirit Ore with a chance based on the enchantment level. | Changes; Maximum skill level: 2 to 7; Maximum learning level: 90 to 95; Casting time: 2.5 sec. to 2 sec.; Enchantment effect; Fire Mark duration: 3 sec. to 5 sec.; Added; Spirit Ore consumption: 5 pcs.; Consumes Spirit Ore with a chance based on the enchantment level. |
| Incendiary Shot | Changes; Maximum skill level: 5 to 6; Casting time: 2 sec. to 1.5 sec.; Defense Ignore: 5% to 10%; Ignite debuff; HP Recovery Potions' Effect -5%; Duration: 5 sec.; Added; Spirit Ore consumption: 1 pc. | Changes; Maximum skill level: 5 to 6; Casting time: 2 sec. to 1.5 sec.; Defense Ignore: 5% to 10%; Ignite debuff; HP Recovery Potions' Effect -5%; Duration: 5 sec.; Added; Spirit Ore consumption: 1 pc. |
| Incendiary Piercing | Changes; Maximum skill level: 5 to 6; Maximum learning level: 93 to 95; Defense Ignore: 10% to 15%; Added; Spirit Ore consumption: 1 pc. | Changes; Maximum skill level: 5 to 6; Maximum learning level: 93 to 95; Defense Ignore: 10% to 15%; Added; Spirit Ore consumption: 1 pc. |
| Steady Aim | Changed; Spirit Ore consumption: 4 to 100 pcs.; P. Atk. +500 to +3,000; Removed; Basic Critical Damage +25%; P. Accuracy +6; Added; P. Skill Cooldown -10%; Speed +5; Using Double Shot has a 50% chance to trigger an additional attack. | Changed; Spirit Ore consumption: 4 to 100 pcs.; P. Atk. +500 to +3,000; Removed; Basic Critical Damage +25%; P. Accuracy +6; Added; P. Skill Cooldown -10%; Speed +5; Using Double Shot has a 50% chance to trigger an additional attack. |
| Battle Senses +3 | Changed; P. Atk. has been increased.; Added; P. Skill Power +5%; P. Skill Critical Damage +10% | Changed; P. Atk. has been increased.; Added; P. Skill Power +5%; P. Skill Critical Damage +10% |

### Moonlight Sentinel

| Skill name | Changes | Changes |
|---|---|---|
| Legendary Shot | Removed; P. Skill Power +10%; Max HP -30%; Added; An additional attack has a 10% chance to cancel the following buffs: Opal - Special Property; Shelter/ Shelter: Master; Amadeus - Si/ Amadeus - Si: Cantabile; Shield of Faith | Removed; P. Skill Power +10%; Max HP -30%; Added; An additional attack has a 10% chance to cancel the following buffs: Opal - Special Property; Shelter/ Shelter: Master; Amadeus - Si/ Amadeus - Si: Cantabile; Shield of Faith |
| Legendary Archer | Max HP +10%; P. Atk. +25%; P. Skill Critical Rate +20%; P. Skill Critical Damage +20%; P. Skill Critical Damage +20; P. Skill Power +2%; PvE damage +5%; Received P. Skill Critical Rate -2%; Melee Weapon Resistance +10%; Using Lethal Shot triggers an additional attack.; Trigger rate: 50% | Max HP +10%; P. Atk. +25%; P. Skill Critical Rate +20%; P. Skill Critical Damage +20%; P. Skill Critical Damage +20; P. Skill Power +2%; PvE damage +5%; Received P. Skill Critical Rate -2%; Melee Weapon Resistance +10%; Using Lethal Shot triggers an additional attack.; Trigger rate: 50% |
| Legendary Archer: Master | Max HP +20%; P. Atk. +30%; P. Def. +3,000; P. Skill Critical Rate +20%; P. Skill Critical Damage +20%; P. Skill Critical Damage +20; P. Skill Power +2%; PvE damage +10%; Received P. Skill Critical Rate -2%; Melee Weapon Resistance +10%; Pull Atk. Rate +20%; Using Lethal Shot triggers a powerful additional attack.; Trigger rate: 50% | Max HP +20%; P. Atk. +30%; P. Def. +3,000; P. Skill Critical Rate +20%; P. Skill Critical Damage +20%; P. Skill Critical Damage +20; P. Skill Power +2%; PvE damage +10%; Received P. Skill Critical Rate -2%; Melee Weapon Resistance +10%; Pull Atk. Rate +20%; Using Lethal Shot triggers a powerful additional attack.; Trigger rate: 50% |
| Target Lock | Changes; Attack range +500 to +300; P. Atk. +400 to +600; Removed; When using a bow, P. Atk. +10%; When used, the effect can be active together with Ultimate Evasion.; Received Damage +10%; Special effect; Light Arrow Rain to Piercing; Added; Special effect; Gust Shot to Gust Piercing | Changes; Attack range +500 to +300; P. Atk. +400 to +600; Removed; When using a bow, P. Atk. +10%; When used, the effect can be active together with Ultimate Evasion.; Received Damage +10%; Special effect; Light Arrow Rain to Piercing; Added; Special effect; Gust Shot to Gust Piercing |
| Water Arrow Rain | Changes; Maximum skill level: 2 to 7; Maximum learning level: 89 to 95; Spirit Ore consumption at +0 enchantment: 0 to 5 pcs.; Casting time: 2 sec. to 1.5 sec.; Enchantment effect changed; The number of targets has been increased.; Removed; Moisture debuff; Added; Consumes Spirit Ore with a chance based on the enchantment level. | Changes; Maximum skill level: 2 to 7; Maximum learning level: 89 to 95; Spirit Ore consumption at +0 enchantment: 0 to 5 pcs.; Casting time: 2 sec. to 1.5 sec.; Enchantment effect changed; The number of targets has been increased.; Removed; Moisture debuff; Added; Consumes Spirit Ore with a chance based on the enchantment level. |
| Water Piercing | Changes; Maximum skill level: 2 to 7; Maximum learning level: 90 to 95; Casting time: 2.5 sec. to 2 sec.; Enchantment effect changed; Water Mark duration: 3 sec. to 5 sec.; Added; Spirit Ore consumption: 5 pcs.; Consumes Spirit Ore with a chance based on the enchantment level. | Changes; Maximum skill level: 2 to 7; Maximum learning level: 90 to 95; Casting time: 2.5 sec. to 2 sec.; Enchantment effect changed; Water Mark duration: 3 sec. to 5 sec.; Added; Spirit Ore consumption: 5 pcs.; Consumes Spirit Ore with a chance based on the enchantment level. |
| Freezing Shot | Changes; Maximum skill level: 5 to 6; Casting time: 2 sec. to 1.5 sec.; Defense Ignore: +5% to 10%; Cold debuff; All received Skill Critical Rate +5%; Duration: 5 sec.; Added; Spirit Ore consumption: 1 pc. | Changes; Maximum skill level: 5 to 6; Casting time: 2 sec. to 1.5 sec.; Defense Ignore: +5% to 10%; Cold debuff; All received Skill Critical Rate +5%; Duration: 5 sec.; Added; Spirit Ore consumption: 1 pc. |
| Freezing Piercing | Changes; Maximum skill level: 5 to 6; Maximum learning level: 93 to 95; Defense Ignore: 10% to 15%; Added; Spirit Ore consumption: 1 pc. | Changes; Maximum skill level: 5 to 6; Maximum learning level: 93 to 95; Defense Ignore: 10% to 15%; Added; Spirit Ore consumption: 1 pc. |
| Alacrity | Changes; Spirit Ore consumption: 4 to 100 pcs.; P. Atk. +500 to +3,000; Added; P. Skill Critical Rate +7%; P. Skill Critical Damage +7%; Using Double Shot has a 50% chance to trigger an additional attack. | Changes; Spirit Ore consumption: 4 to 100 pcs.; P. Atk. +500 to +3,000; Added; P. Skill Critical Rate +7%; P. Skill Critical Damage +7%; Using Double Shot has a 50% chance to trigger an additional attack. |
| Elven Senses +3 | Changed; P. Atk. has been increased.; P. Skill Power +5%; Added; P. Skill Critical Rate +5%; P. Skill Critical Damage +5% | Changed; P. Atk. has been increased.; P. Skill Power +5%; Added; P. Skill Critical Rate +5%; P. Skill Critical Damage +5% |

### Ghost Sentinel

| Skill name | Changes | Changes |
|---|---|---|
| Legendary Shot | Removed; P. Skill Power +10%; Max HP -30% | Removed; P. Skill Power +10%; Max HP -30% |
| Legendary Archer | Max HP +10%; P. Atk. +25%; P. Skill Critical Rate +20%; P. Skill Critical Damage +20%; P. Skill Critical Damage +20; P. Skill Power +2%; PvE damage +5%; Received P. Skill Critical Rate -2%; Melee Weapon Resistance +10%; Using Lethal Shot triggers an additional attack.; Trigger rate: 50% | Max HP +10%; P. Atk. +25%; P. Skill Critical Rate +20%; P. Skill Critical Damage +20%; P. Skill Critical Damage +20; P. Skill Power +2%; PvE damage +5%; Received P. Skill Critical Rate -2%; Melee Weapon Resistance +10%; Using Lethal Shot triggers an additional attack.; Trigger rate: 50% |
| Legendary Archer: Master | Max HP +20%; P. Atk. +30%; P. Def. +3,000; P. Skill Critical Rate +20%; P. Skill Critical Damage +20%; P. Skill Critical Damage +20; P. Skill Power +5%; PvE damage +10%; Received P. Skill Critical Rate -2%; Melee Weapon Resistance +10%; Pull Atk. Rate +20%; Using Lethal Shot triggers a powerful additional attack.; Trigger rate: 50% | Max HP +20%; P. Atk. +30%; P. Def. +3,000; P. Skill Critical Rate +20%; P. Skill Critical Damage +20%; P. Skill Critical Damage +20; P. Skill Power +5%; PvE damage +10%; Received P. Skill Critical Rate -2%; Melee Weapon Resistance +10%; Pull Atk. Rate +20%; Using Lethal Shot triggers a powerful additional attack.; Trigger rate: 50% |
| Target Lock | Changes; Attack range +500 to +300; P. Atk. +500 to +700; Removed; When using a bow, P. Atk. +10%; When used, the effect can be active together with Ultimate Evasion.; Received Damage +10%; Special effect; Light Arrow Rain to Piercing; Added; Special effect; Gust Shot to Gust Piercing | Changes; Attack range +500 to +300; P. Atk. +500 to +700; Removed; When using a bow, P. Atk. +10%; When used, the effect can be active together with Ultimate Evasion.; Received Damage +10%; Special effect; Light Arrow Rain to Piercing; Added; Special effect; Gust Shot to Gust Piercing |
| Storm Arrow Rain | Changes; Maximum skill level: 2 to 7; Maximum learning level: 89 to 95; Spirit Ore consumption at +0 enchantment: 0 to 5 pcs.; Casting time: 2 sec. to 1.5 sec.; Enchantment effect changed; The number of targets has been increased.; Removed; Flurry debuff; Added; Consumes Spirit Ore with a chance based on the enchantment level. | Changes; Maximum skill level: 2 to 7; Maximum learning level: 89 to 95; Spirit Ore consumption at +0 enchantment: 0 to 5 pcs.; Casting time: 2 sec. to 1.5 sec.; Enchantment effect changed; The number of targets has been increased.; Removed; Flurry debuff; Added; Consumes Spirit Ore with a chance based on the enchantment level. |
| Storm Piercing | Changes; Maximum skill level: 2 to 7; Maximum learning level: 90 to 95; Casting time: 2.5 sec. to 2 sec.; Enchantment effect changed; Storm Mark duration: 3 sec. to 5 sec.; Added; Spirit Ore consumption: 5 pcs.; Consumes Spirit Ore with a chance based on the enchantment level. | Changes; Maximum skill level: 2 to 7; Maximum learning level: 90 to 95; Casting time: 2.5 sec. to 2 sec.; Enchantment effect changed; Storm Mark duration: 3 sec. to 5 sec.; Added; Spirit Ore consumption: 5 pcs.; Consumes Spirit Ore with a chance based on the enchantment level. |
| Wind Shot | Changes; Maximum skill level: 5 to 6; Maximum learning level: 93 to 95; Casting time: 2 sec. to 1.5 sec.; Defense Ignore: +5% to 10%; Breeze debuff changed; All received Skill Critical Damage -5%; Duration: 5 sec.; Added; Spirit Ore consumption: 1 pc. | Changes; Maximum skill level: 5 to 6; Maximum learning level: 93 to 95; Casting time: 2 sec. to 1.5 sec.; Defense Ignore: +5% to 10%; Breeze debuff changed; All received Skill Critical Damage -5%; Duration: 5 sec.; Added; Spirit Ore consumption: 1 pc. |
| Wind Piercing | Changes; Maximum skill level: 5 to 6; Maximum learning level: 93 to 95; Defense Ignore: 10% to 15%; Added; Spirit Ore consumption: 1 pc. | Changes; Maximum skill level: 5 to 6; Maximum learning level: 93 to 95; Defense Ignore: 10% to 15%; Added; Spirit Ore consumption: 1 pc. |
| Eagle Eye | Changed; Spirit Ore consumption: 4 to 100 pcs.; P. Atk. +500 to +3,000; P. Skill Critical Damage +12% to +15%; Removed; Basic Critical Damage +20%; P. Accuracy +3; Added; Atk. Spd. +10%; P. Skill Cooldown -10%; Speed +5; Using Double Shot has a 50% chance to trigger an additional attack. | Changed; Spirit Ore consumption: 4 to 100 pcs.; P. Atk. +500 to +3,000; P. Skill Critical Damage +12% to +15%; Removed; Basic Critical Damage +20%; P. Accuracy +3; Added; Atk. Spd. +10%; P. Skill Cooldown -10%; Speed +5; Using Double Shot has a 50% chance to trigger an additional attack. |
| Dark Elven Senses +3 | Changed; P. Atk. has been increased.; Added; P. Skill Power +5%; P. Skill Critical Rate +10% | Changed; P. Atk. has been increased.; Added; P. Skill Power +5%; P. Skill Critical Rate +10% |

- ⬜ As some Archer skills have been removed or changed, the items and SP spent on learning them have been returned to the private warehouse

| Class | Skill name |
|---|---|
| Common skills | Triple Shot |
| Common skills | Thorn Shot |
| Common skills | Holding Shot |
| Common skills | True Aim |
| Common skills | Binding Shot |
| Sagittarius | Arrow Rain |

- ⬜ Some skills have been reset and must be learned again. The skills can be learned manually using the received SP Scrolls and the corresponding materials

### Death Knight

- ⬜ The levels of the following buffs have been expanded: Call of Flame, Frost and Lightning
- ⬜ The debuffs of the triggered skills have been changed: Death Fire, Death Frostbite and Death Lightning

| Skill name | Description |
|---|---|
| Rare; Call of Flame Lv. 3; Call of Frost Lv. 3; Call of Lightning Lv. 3 | Item consumption; Consumes 120 Spirit Ore.; Basic effect; P. Atk. +700 to +10%; (New) P. Skill Damage Bonus +5%; (New) Imprisonment Atk. Rate +25%; Skill enhancement; Punishment to Capital Punishment; When using Capital Punishment, applies the Death Flame/ Death Freeze/ Death Lightning debuff to the enemy.; Death Flame, Death Freeze, Death Lightning; In PvE: P./ M. Def. -30%; In PvP: Imprisonment Resistance -15% |

- ⬜ While Call of Flame, Frost or Lightning is active, the Punishment skill is enhanced as follows:

| Skill name | Description |
|---|---|
| Capital Punishment | Radius: 70 to 300; Casting time: 2 sec. to 1 sec.; Deals P. damage: 1 to 2 attacks. |

- ⬜ The existing Transcendent Punishment is replaced by Transcendent Capital Punishment
- ⬜ The effects of the following buffs have been changed: Lightning Wipeout, Flame and Frost Wipeout

| Skill name | Description |
|---|---|
| Enhanced; Flame Wipeout Lv. 1-15; Frost Wipeout Lv. 1-15; Lightning Wipeout Lv. 1-15 | Radius: 70 to 300; Casting time: 2 sec. to 1 sec. |

- ⬜ The effects of the following buffs have been adjusted: Flaming Body and Dark Form

| Skill name | Description (maximum level) |
|---|---|
| Flaming Body; (Infernal Form) | Item consumption; Consumes 90 Spirit Ore.; Basic effect; Basic Critical Rate +35 to P. Skill Critical Rate +10%; Basic Critical Damage +300 to P. Skill Critical Damage +5%; (Speed +5); Skill enhancement; Burning Field/ Freezing Area/ Storm and Lightning to Blazing Hell/ Freezing Hell/ Electric Hell |

- ⬜ While Flaming Body or Infernal Form is active, the Burning Field, Frozen Field and Lightning Storm skills are enhanced as follows:

| Skill name | Description |
|---|---|
| Rare; Blazing Hell; Freezing Hell; Electric Hell | Item consumption; Consumes 2 Spirit Ore.; Attack area: 300 around the caster to 300 around the target; Casting time: 2.5 sec. to 2 sec.; Cooldown: fixed 30 sec. to non-fixed 16 sec.; Number of targets: 6 to 12; Basic effect; Deals P. damage to enemies 3 times.; Then triggers an additional attack that deals P. damage.; Applies the Burning Swamp/ Frozen Swamp/ Storm Swamp debuff to enemies. |

- ⬜ The Roar of Death buff has been improved

| Skill name | Description (maximum level) |
|---|---|
| Roar of Death | Item consumption; Consumes 300 Spirit Ore.; Basic effect; (New) P. Skill Critical Damage +10%; (New) AoE Skill Damage +5% |

- ⬜ The Hellfire skill has been improved as follows:
- ⬜ The levels of the attack skill have been expanded Hellfire. Its power when enchanted has also been increased

| Skill name | Level | P. damage (enchanted skills only) | P. damage (enchanted skills only) |
|---|---|---|---|
|  |  | Before | After |
| Rare; Hellfire +1; Hellfire +2; Hellfire +3 | 1 | 7708 | 8910 |
| Rare; Hellfire +1; Hellfire +2; Hellfire +3 | 2 | 7817 | 9139 |
| Rare; Hellfire +1; Hellfire +2; Hellfire +3 | 3 | 7927 | 9374 |
| Rare; Hellfire +1; Hellfire +2; Hellfire +3 | 4 | 8037 | 9615 |
| Rare; Hellfire +1; Hellfire +2; Hellfire +3 | 5 | 8149 | 9862 |
| Rare; Hellfire +1; Hellfire +2; Hellfire +3 | 6 | 8258 | 10115 |
| Rare; Hellfire +1; Hellfire +2; Hellfire +3 | 7 | 8368 | 10375 |
| Rare; Hellfire +1; Hellfire +2; Hellfire +3 | 8 | 8480 | 10642 |
| Rare; Hellfire +1; Hellfire +2; Hellfire +3 | 9 | 8590 | 10915 |
| Rare; Hellfire +1; Hellfire +2; Hellfire +3 | 10 | 8699 | 11195 |
| Rare; Hellfire +1; Hellfire +2; Hellfire +3 | 11 | 8811 | 11483 |
| Rare; Hellfire +1; Hellfire +2; Hellfire +3 | 12 | 8923 | 11778 |
| Rare; Hellfire +1; Hellfire +2; Hellfire +3 | 13 | 9032 | 12080 |
| Rare; Hellfire +1; Hellfire +2; Hellfire +3 | 14 | 9144 | 12390 |
| Rare; Hellfire +1; Hellfire +2; Hellfire +3 | 15 | 9256 | 12708 |
| Rare; Hellfire +1; Hellfire +2; Hellfire +3 | 16 | 9533 | 13034 |
| Rare; Hellfire +1; Hellfire +2; Hellfire +3 | 17 | 9817 | 13369 |
| Rare; Hellfire +1; Hellfire +2; Hellfire +3 | 18 | 10111 | 13712 |
| Rare; Hellfire +1; Hellfire +2; Hellfire +3 | (New) 19 | 10413 | 14064 |
| Rare; Hellfire +1; Hellfire +2; Hellfire +3 | (New) 20 | 10724 | 14425 |

- ⬜ Spirit Ore is now consumed on enchanted skill use with a non-fixed chance

| Spirit Ore consumption | Enchantment +1 | Enchantment +2 | Enchantment +3 |
|---|---|---|---|
| Spirit Ore Sealed x3 | 15% | 20% | 25% |
| Spirit Ore Sealed x5 | 15% | 20% | 25% |
| Spirit Ore Sealed x7 | 35% | 30% | 25% |
| Spirit Ore Sealed x9 | 35% | 30% | 25% |

- ⬜ The Defense Ignore effect has been enhanced:

| Enchantment | Before | After |
|---|---|---|
| +0 | Ignores 15% of the target's defense. | Ignores 15% of the target's defense. |
| +1 | Ignores 15% of the target's defense. | Ignores 20% of the target's defense. |
| +2 | Ignores 15% of the target's defense. | Ignores 20% of the target's defense. |
| +3 | Ignores 15% of the target's defense. | Ignores 25% of the target's defense. |

- ⬜ The Death Guard buff has been improved

| Skill name | Description (maximum level) |
|---|---|
| Enhanced; Death Guard | Item consumption; Consumes 60 Spirit Ore.; Basic effect; PvE damage +10%; P./ M. Def. +500 to +10%; When damage is taken, applies the Death Shield buff to the character.; Max HP +3,000 and instant recovery to Max HP +25% and instant recovery; (New) P./ M. Def. +20% |

- ⬜ The anomaly effect of Deadly Pull has been improved

| Skill name | Description |
|---|---|
| Deadly Pull; (Flame Whip) | Using Deadly Pull (Flame Whip) applies the Deadly Touch debuff to the enemy.; All received Critical Rate +10%; (New) Imprisonment Resistance -10% |

- ⬜ The effect of the passive skill Acceleration has been improved

| Skill name | Description (maximum level) |
|---|---|
| Acceleration | Basic effect; On attack, triggers Rapid Acceleration to On attack, triggers Deadly Pierce.; Deadly Piercing; P./ M. Def. +2,000; Imprisonment Atk. Rate +15% |

- ⬜ The enchantment effect of the passive skill Deadly Resilience has been improved

| Skill name | Description (at +3 enchantment) |
|---|---|
| Enhanced; Deadly Resilience +1; Deadly Resilience +2; Deadly Resilience +3 | Basic effect; Max HP +2,000; Debuff/ Anomaly Resistance +40% to +30%; P. Skill Critical Rate +15%; (New) PvE P. Skill Damage Bonus +10% |

- ⬜ The effect of the passive skill Undying Body has been improved

| Skill name | Description (maximum level) |
|---|---|
| Undying Body | Before: When using Punishment, with a 15% chance, the Death Knight form attacks together with the character.; When using Fist of Fury, has a 20% chance to deliver a more powerful blow. |
| Undying Body | After: (New) Received Healing -1%; Using the following skills triggers an additional attack that deals P. damage.; Trigger rate: 20%; Punishment; Capital Punishment; Fist of Fury |

- ⬜ The transformation skill effect has been improved: Ultimate Death Knight and Ultimate Death Knight: Master

| `[Heroic]`; Ultimate Death Knight | `[Legendary]`; Ultimate Death Knight: Master |
|---|---|
| Transforms the character into a true Death Knight, cursed by Valakas the Fire Dragon but granted the ability to command immense power.; P. Atk. +2,000; P. Atk. +20%; P. Def. +1,000; P. Def. +10%; P. Skill Critical Rate +20%; P. Skill Critical Damage +10%; P. Skill Damage Bonus +10%; All Skill Power +5%; All Weapon Resistance +5%; PvP damage +6%; Atk. Spd. +10%; Speed +10; Increases Sacred Attack Resistance.; Reduces the Received Healing penalty. | Those with a strong enough will to resist the devastating curse became Death Knights of incredible power.; P. Atk. +4,000; P. Atk. +40%; P. Def. +2,000; P. Def. +20%; P. Skill Critical Rate +40%; P. Skill Critical Damage +30%; P. Skill Damage Bonus +20%; All Skill Power +10%; All Weapon Resistance +10%; PvP damage +6%; Atk. Spd. +20%; Speed +20; Pull/ Imprisonment Atk. Rate +40%; Pull/ Imprisonment Resistance +20%; Increases Sacred Attack Resistance.; Reduces the Received Healing penalty.; On attack, applies the Impending Death Whisper.; Trigger rate: 1%; Duration: 6 sec.; Impending Death Whisper; Resets the cooldown of Hellfire.; Debuff/ Anomaly Resistance +20%; P. Skill Critical Rate +16%; P. Skill Critical Damage +12%; Damage +4%; Skills do not consume DP. |

- ⬜ The additional attack against enemies affected by Mark of Doom has been improved as follows:

| Before | After |
|---|---|
| Ignores 5% of the target's defense. | Ignores 20% of the target's defense. |

- ⬜ The additional attacks of the following skills Burning Field, Frozen Field, Lightning Storm have been improved as follows
- ⬜ The Defense Ignore effect of the Burning, Frost and Electric Hell

| Before | After |
|---|---|
| Ignores 5% of the target's defense. | Ignores 15% of the target's defense. |

### Dominator

- ⬜ Self-buffs have been merged and improved
- ⬜ The skill must be learned in the Skills window before it can be used

| Skill name | Level | Learning level | Effect after merging |
|---|---|---|---|
| Pa'agrio's Glory | 1 | 58 | M. Atk. +15%; P. Def. +20%; M. Def. +15%; M. Skill Cooldown -15%; M. Skill Critical Damage +200; Item consumption: Spirit Ore Sealed x18 |
| Pa'agrio's Glory | 2 | 72 | M. Atk. +25%; P. Def. +25%; M. Def. +30%; All Skill Power +5%; M. Skill Cooldown -15%; M. Skill Critical Damage +200; Item consumption: Spirit Ore Sealed x25 |
| Pa'agrio's Glory | 3 | 85 | M. Atk. +100; M. Atk. +34%; P. Def. +100; P. Def. +29%; M. Def. +100; M. Def. +34%; All Skill Power +5%; M. Skill Cooldown -15%; M. Skill Critical Damage +200; Item consumption: Spirit Ore Sealed x50 |
| Pa'agrio's Immunity | 1 | 40 | M. Atk. +100; P. Def. +300; M. Skill Critical Rate +1%; Received M. Skill Critical Damage -10%; Debuff/ Anomaly Resistance +20%; Item consumption: Spirit Ore Sealed x20 |
| Pa'agrio's Immunity | 2 | 48 | M. Atk. +200; P. Def. +480; M. Skill Critical Rate +2%; Received M. Skill Critical Damage -15%; Debuff/ Anomaly Resistance +25%; Item consumption: Spirit Ore Sealed x25 |
| Pa'agrio's Immunity | 3 | 56 | M. Atk. +300; P. Def. +650; M. Skill Critical Rate +3%; Received M. Skill Critical Damage -20%; Debuff/ Anomaly Resistance +30%; Item consumption: Spirit Ore Sealed x30 |
| Prophecy of Pa'agrio | 1 | 76 | Max CP +20%; Speed +12; Casting Spd. +10%; Casting Spd. +50; M. Skill Critical Rate +15%; M. Skill Critical Damage +15%; CP Recovery Bonus +20%; PvE damage +23%; Item consumption: Spirit Ore Sealed x65 |
| Prophecy of Pa'agrio | 2 | 82 | Max CP +30% (instant recovery); Speed +15; Casting Spd. +15%; Casting Spd. +50; M. Skill Critical Rate +20%; M. Skill Critical Damage +20%; CP Recovery Bonus +40%; PvE damage +35%; Item consumption: Spirit Ore Sealed x80 |

- ⬜ The skills listed below have been removed
- ⬜ SP and items spent on the removed skills have been placed in the characters' private warehouses
- ⬜ Battlefield Glory
- ⬜ Battle Cry
- ⬜ Pa'agrio's Wisdom
- ⬜ Pa'agrio's Immunity
- ⬜ Pa'agrio's Power
- ⬜ Pa'agrio's Fist
- ⬜ Prophecy of Pa'agrio

### Doomcryer

- ⬜ Self-buffs have been merged and improved
- ⬜ The skill must be learned in the Skills window before it can be used

| Skill name | Level | Learning level | Effect after merging |
|---|---|---|---|
| Chant of Glory | 1 | 58 | M. Atk. +15%; P. Def. +20%; M. Def. +15%; Max MP +300; M. Skill MP Consumption -15%; Item consumption: Spirit Ore Sealed x18 |
| Chant of Glory | 2 | 72 | M. Atk. +25%; P. Def. +25%; M. Def. +30%; Max MP +300; All Skill Power +5%; M. Skill MP Consumption -15%; Item consumption: Spirit Ore Sealed x25 |
| Chant of Glory | 3 | 85 | M. Atk. +100; M. Atk. +34%; P. Def. +100; P. Def. +29%; M. Def. +100; M. Def. +34%; All Skill Power +5%; Max MP +300; M. Skill MP Consumption -15%; Item consumption: Spirit Ore Sealed x50 |
| Chant of Vampire | 1 | 40 | Speed +2; Debuff/ Anomaly Resistance +10%; Has an 80% chance to convert 7% of damage dealt into HP.; Item consumption: Spirit Ore Sealed x20 |
| Chant of Vampire | 2 | 48 | Speed +5; Debuff/ Anomaly Resistance +15%; Has an 80% chance to convert 9% of damage dealt into HP.; Item consumption: Spirit Ore Sealed x25 |
| Chant of Vampire | 3 | 56 | Speed +5; Buff Cancel Resistance +30%; Debuff/ Anomaly Resistance +20%; Has a 15% chance to reflect a magic debuff.; Has an 80% chance to convert 9% of damage dealt into HP.; Item consumption: Spirit Ore Sealed x30 |
| Chant of Prophecy | 1 | 76 | Casting Spd. +10%; Speed +2; M. Skill Critical Damage +15%; M. Skill Critical Rate +15%; Received basic Critical Damage -30%; Received basic Critical Rate -30%; Reflects 10% of received damage.; HP Recovery Bonus +20%; MP Recovery Bonus +20%; PvE damage +23%; Item consumption: Spirit Ore Sealed x65 |
| Chant of Prophecy | 2 | 82 | Max HP +10% (instant recovery); Casting Spd. +15%; Speed +5; M. Skill Critical Damage +20%; M. Skill Critical Rate +20%; Received basic Critical Damage -30%; Received basic Critical Rate -30%; Reflects 10% of received damage.; HP Recovery Bonus +40%; MP Recovery Bonus +40%; PvE damage +35%; Item consumption: Spirit Ore Sealed x80 |

- ⬜ The skills listed below have been removed
- ⬜ SP and items spent on the removed skills have been placed in the characters' private warehouses
- ⬜ Battlefield Glory
- ⬜ Battle Cry
- ⬜ Chant of Invocation
- ⬜ Chant of Vampire
- ⬜ Chant of Spirit
- ⬜ Chant of Protection
- ⬜ Prophecy of Victory

### Cardinal, Eva's Saint and Shillien Saint

- ⬜ The effect and description of Favorable Cover have been changed

| Previous Lv. 1 | New Lv. 1 |
|---|---|
| Uses magic to change into a defensive stance.; Max HP +10%; P. Def. +10%; Speed +5 | Ultimate-type skill; Uses magic to change into a defensive stance.; Max HP +50; Max HP +10%; P. Def. +10%; Speed +5 |
| Previous Lv. 2 | New Lv. 2 |
| Uses magic to change into a defensive stance.; Max HP +15%; P. Def. +15%; Speed +7 | Ultimate-type skill; Uses magic to change into a defensive stance.; Max HP +100; Max HP +15%; P. Def. +15%; Speed +7 |
| Previous Lv. 3 | New Lv. 3 |
| Uses magic to change into a defensive stance.; Max HP +20%; P. Def. +20%; Speed +10 | Ultimate-type skill; Uses magic to change into a defensive stance.; Max HP +150; Max HP +20%; P. Def. +20%; Speed +10 |

- ⬜ A new Ultimate skill, Favorable Cover: Saved Life, has been added
- ⬜ Skill has been added for all Healer classes
- ⬜ The skill can be learned at Lv. 76 by using an Superior Spellbook

| Favorable Cover: Saved Life |
|---|
| Buff; MP Consumption: 60; Consumes 30 Spirit Ore.; Casting time: 3 sec.; Cooldown: 5 min.; Duration: 1 min.; Target information; Applies to a single target.; Ultimate-type skill; Uses magic to change into a defensive stance.; Max HP +200; Max HP +20%; P. Def. +20%; P. Def. +500; Speed +10; M. Def. +500; Debuff/ Anomaly Resistance +10%; Received AoE Skill Damage -3% |

### Other skills

- ⬜ Heavy Armor Mastery and Light Armor Mastery have been merged into the new Warrior Armor Mastery and Combat Armor Mastery skills, which apply their effects while heavy or light armor is equipped
- ⬜ Armor requirements have been changed for the following skills: Dwarven Armor Mastery, Summoner's Armor Mastery and Priest's Armor Mastery. The final combined value is now applied when the corresponding armor types are equipped
- ⬜ Caster Armor Mastery, Magic Armor Mastery, Heavy Armor Mastery and Light Armor Mastery have been replaced with Enchanter Mastery (Hierophant) and Shaman's Defense Mastery (Dominator and Doomcryer). Their effects no longer depend on the equipped armor type
- ⬜ Shaman Armor Mastery skills (Dominator and Doomcryer) and Light Armor Mastery (Shooting Master) have been replaced with Shaman's Defense Mastery and Sylph Armor Mastery respectively
- ⬜ The effect of Magician's Curiosity now applies not only to magic armor, but also to light armor
- ⬜ Dominator and Doomcryer classes can no longer learn Magician's Curiosity
- ⬜ Fixed an issue where the skill type of Elemental Nurture (Elemental Master) was classified as an anomaly/debuff

## Items

### Celestial Armor

- ⬜ A new armor type has been added

| Armor Types | Armor Types | Armor Types | Armor Types | Armor Types |
|---|---|---|---|---|
| Celestial Armor - Helmet | Celestial Armor - Gauntlets | Celestial Armor - Boots | Celestial Armor - Upper | Celestial Armor - Lower |
| Celestial Armor - Helmet Sealed | Celestial Armor - Gauntlets Sealed | Celestial Armor - Boots Sealed | Celestial Armor - Upper Sealed | Celestial Armor - Lower Sealed |

- ⬜ The new armor can be enchanted using a Scroll: Enchant Legendary Equipment
- ⬜ Switch between the tabs to view the enchant effects
- ⬜ Only the basic (+0) armor effects are shown below. All effects are available on each armor item's page
- ⬜ Helmet
- ⬜ Gauntlets
- ⬜ Boots
- ⬜ Upper

**Lower**

| Name | Description |
|---|---|
| Celestial Armor - Helmet | <Base effect>; STR +2; INT +2; DEX +2; WIT +2; CON +2; MEN +2; P. Atk. +1000; M. Atk. +1000; P. Def. +5000; M. Def. +5000; Damage bonus +10%; Skill Power +10%; Received Skill Critical Damage -10%; Gloves P. Def. +20; <Special effect>; Time of Wonders; Buff: When hit, recovers 20,000 HP every 2 sec.; Trigger rate: 5%; Duration: 5 sec.; Trigger cooldown: 60 sec. |
| Name | Description |
|---|---|
| Celestial Armor - Gauntlets | <Base effect>; STR +3; INT +3; DEX +3; WIT +3; CON +3; MEN +3; Max HP +2000; Overweight limit +1000; P. Def. +2500; M. Def. +2500; Skill Power +14.8%; Skill Critical Damage +300; Boots P. Def. +20; <Special effect>; Guard Break; Debuff: Removes a barrier from the target on attack. All Critical Rate -50%, all Critical Damage -50%.; Trigger rate: 5%; Duration: 10 sec.; Trigger cooldown: 10 sec. |
| Name | Description |
|---|---|
| Celestial Armor - Boots | <Base effect>; STR +4; INT +4; CON +4; MEN +4; Max HP +1000; Overweight limit +1000; P. Def. +1000; M. Def. +1000; Speed +10; Enhanced Body 12%; Skill cooldown -3%; Upper Armor P. Def. +20; <Special effect>; Cleanse of Destiny; Buff: Removes debuffs/ anomalies, when hit. Debuff/ Anomaly Resistance +80%, Skill Evasion +70%, Received Healing +30%.; Trigger rate: 5%; Duration: 5 sec.; Trigger cooldown: 30 sec. |
| Name | Description |
|---|---|
| Celestial Armor - Upper | <Base effect>; STR +2; INT +2; DEX +2; WIT +2; Max HP +1500; Max MP +1000; Paralysis Resistance +25%; Shock Resistance +25%; Sleep Resistance +25%; Hold Resistance +25%; Silence Resistance +25%; Fear Resistance +25%; Knockback/ Knockdown Resistance +10%; Overweight limit +1500; Received AoE Skill Damage -10%; Skill Evasion +25%; Lower Armor P. Def. +20; <Special effect>; Aether Bind; Debuff: Immobilizes the target, when hit.; Trigger rate: 10%; Duration: 5 sec.; Aether Defense; Buff: With a 50% chance when hit, grants resistance to skill-interrupting effects and the Broken Weapon/ Armor Annihilation effects.; Trigger rate: 5%; Duration: 10 sec.; Trigger cooldown: 60 sec. |
| Name | Description |
|---|---|
| Celestial Armor - Lower | <Base effect>; DEX +2; WIT +2; CON +2; MEN +2; Max HP +2000; Max MP +500; Paralysis Resistance +25%; Shock Resistance +25%; Sleep Resistance +25%; Hold Resistance +25%; Silence Resistance +25%; Fear Resistance +25%; Knockback/ Knockdown Resistance +10%; Overweight limit +1000; Received AoE Skill Damage -15%; Received damage -10%; Helmet P. Def. +20; <Special effect>; Aether Protection; Buff: When hit, increases P./ M. Def. by 15% of Max HP. Also, damage from multiattack skills (2+ hits) -10%, received damage -20%.; Trigger rate: 5%; Duration: 10 sec.; Trigger cooldown: 10 sec. |

- ⬜ The effects of Celestial Armor - Upper/Lower differ depending on the equipped upper and lower armor types

| Mixed Armor Types | Applied Effect |
|---|---|
| Celestial Armor - Upper + Heavy Armor (Lower) | Heavy Armor Effect |
| Celestial Armor - Upper + Light Armor (Lower) | Light Armor Effect |
| Celestial Armor - Upper + Magic Armor (Lower) | Magic Armor Effect |
| Heavy Armor (Upper) + Celestial Armor - Lower | Heavy Armor Effect |
| Light Armor (Upper) + Celestial Armor - Lower | Light Armor Effect |
| Magic Armor (Upper) + Celestial Armor - Lower | Magic Armor Effect |
| Celestial Armor - Upper + Celestial Armor - Lower | All Armor Type Effects |

- ✅ When all Celestial Armor pieces are equipped, an armor visual effect is applied *(client)*
- ⬜ The effect does not apply to Guardians

### Jewels

- ⬜ The maximum level of existing jewels has been increased from 8 to 10

| Jewel | Current Maximum Level | New Maximum Level |
|---|---|---|
| Ruby | Lv. 8 | Lv. 10 |
| Sapphire | Lv. 8 | Lv. 10 |
| Emerald | Lv. 8 | Lv. 10 |
| Aquamarine | Lv. 8 | Lv. 10 |
| Opal | Lv. 8 | Lv. 10 |
| Amber | Lv. 8 | Lv. 10 |

- ⬜ New jewels can be obtained by compounding Lv. 8-9 jewels (Emeralds, Rubies, Sapphires, Aquamarines, Ambers and Opals)

| Material 1 | Material 2 | On Success | On Failure |
|---|---|---|---|
| Lv. 8 Jewel | Lv. 8 Jewel | Lv. 9 Jewel | Lv. 8 Jewel |
| Lv. 8 Jewel | Lv. 8 Jewelry Box | Lv. 8 Jewelry Box | Lv. 8 Jewel |
| Lv. 8 Jewelry Box | Lv. 8 Jewelry Box | Lv. 9 Jewelry Box | Lv. 8 Jewelry Box |
| Lv. 8 Jewel | Greater Upgrade Stone | Lv. 9 Jewel | Lv. 8 Jewel |
| Lv. 9 Jewel | Lv. 9 Jewel | Lv. 10 Jewel | Lv. 9 Jewel |
| Lv. 9 Jewel | Lv. 9 Jewelry Box | Lv. 10 Jewelry Box | Lv. 9 Jewel |
| Lv. 9 Jewelry Box | Lv. 9 Jewelry Box | Lv. 10 Jewelry Box | Lv. 9 Jewelry Box |
| Lv. 9 Jewel | Greater Upgrade Stone | Lv. 10 Jewel | Lv. 9 Jewel |

- ⬜ The effects of each Jewel level are shown below
- ⬜ Switch between the tabs to view the effects
- ⬜ Ruby
- ⬜ Emerald
- ⬜ Sapphire
- ⬜ Aquamarine
- ⬜ Opal

**Amber**

| Name | Description |
|---|---|
| Ruby Lv. 9 Sealed | <Base effect>; P./ M. Atk. +1500; PvE damage +8.5%; All received Critical Damage -600; Received AoE Skill Damage -5.5%; <Special effect>; Ruby - Special Property (Attack); When triggered in PvE: Based on your attack type, makes an additional attack to nearby enemies (up to 6 targets) on attack.; Additional P. attack: Power 9300.; Additional M. attack: Power 225.; Trigger rate: 5%; When triggered in PvP: Makes an additional attack with 1500 of fixed damage to nearby enemies (up to 6 targets) on attack.; Trigger rate: 5%; Ruby - Special Property (Defense); Buff: When hit, received damage -7%, Suppression Resistance +7%.; P./ M. Def. +700; Trigger rate: 5%; Duration: 5 sec.; Trigger cooldown: 10 sec.; <Compounding>; Materials: Identical jewels and jewelry boxes; In case of failure, the level remains the same, but materials disappear.; Note!; Effects of two identical jewels do not stack; the higher-level jewel takes precedence. |
| Ruby Lv. 10 Sealed | <Base effect>; P./ M. Atk. +3000; PvE damage +9%; All received Critical Damage -700; Received AoE Skill Damage -6%; <Special effect>; Ruby - Special Property (Attack); When triggered in PvE: Based on your attack type, makes an additional attack to nearby enemies (up to 6 targets) on attack.; Additional P. attack: Power 11,500.; Additional M. attack: Power 280.; Trigger rate: 5%; When triggered in PvP: Makes an additional attack with 1800 of fixed damage to nearby enemies (up to 6 targets) on attack.; Trigger rate: 5%; Ruby - Special Property (Defense); Buff: When hit, received damage -10%, Suppression Resistance +10%.; P./ M. Def. +1000; Trigger rate: 5%; Duration: 5 sec.; Trigger cooldown: 10 sec.; Note!; Effects of two identical jewels do not stack; the higher-level jewel takes precedence. |
| Name | Description |
|---|---|
| Emerald Lv. 9 Sealed | <Base effect>; Soulshot/ Spiritshot damage +27%; STR/ INT/ DEX/ WIT/ CON/ MEN +4; P./ M. Atk. +400; P./ M. Def. +500; All received Critical Damage -22%; <Special effect>; Emerald - Mana Recovery; When triggered: With a certain chance, recovers 75 MP when using skills.; Trigger rate: 10%; Trigger cooldown: 3 sec.; <Compounding>; Materials: Identical jewels and jewelry boxes; In case of failure, the current level remains the same, but materials disappear.; Note!; Effects of two identical jewels do not stack; the higher-level jewel takes precedence. |
| Emerald Lv. 10 Sealed | <Base effect>; Soulshot/ Spiritshot damage +30%; STR/ INT/ DEX/ WIT/ CON/ MEN +5; P./ M. Atk. +500; P./ M. Def. +700; All received Critical Damage -25%; <Special effect>; Emerald - Mana Recovery; When triggered: With a certain chance, recovers 80 MP when using skills.; Trigger rate: 10%; Trigger cooldown: 3 sec.; Note!; Effects of two identical jewels do not stack; the higher-level jewel takes precedence. |
| Name | Description |
|---|---|
| Sapphire Lv. 9 Sealed | <Base effect>; P./ M. Atk. +700; P./ M. Def. +1200; Basic Critical Damage +17%; P. Skill Critical Damage +17%; M. Skill Critical Damage +24%; Skill Power +6%; When hit, triggers a special effect.; <Special effect>; Sapphire - Barrier; Buff: When hit, creates a barrier that absorbs 7000 damage.; Duration: 10 sec.; Trigger cooldown: 60 sec.; <Compounding>; Materials: Identical jewels and jewelry boxes; In case of failure, the current level remains the same, but materials disappear.; Note!; Effects of two identical jewels do not stack; the higher-level jewel takes precedence. |
| Sapphire Lv. 10 Sealed | <Base effect>; P./ M. Atk. +1000; P./ M. Def. +1500; All Critical Damage +25%; Skill Power +7%; When hit, triggers a special effect.; <Special effect>; Sapphire - Barrier; Buff: When hit, creates a barrier that absorbs 10,000 damage.; Duration: 10 sec.; Trigger cooldown: 60 sec.; Note!; Effects of two identical jewels do not stack; the higher-level jewel takes precedence. |
| Name | Description |
|---|---|
| Aquamarine Lv. 9 Sealed | <Base effect>; Atk. Spd./ Casting Spd. +23%; Speed +5; Skill cooldown -3%; Acquired XP/ SP +35%; Acquired Magic Lamp XP +7%; <Compounding>; Materials: Identical jewels and jewelry boxes; In case of failure, the current level remains the same, but materials disappear.; Note!; Effects of two identical jewels do not stack; the higher-level jewel takes precedence. |
| Aquamarine Lv. 10 Sealed | <Base effect>; Atk. Spd./ Casting Spd. +24%; Speed +8; Skill cooldown -7%; Acquired XP/ SP +50%; Acquired Magic Lamp XP +10%; Note!; Effects of two identical jewels do not stack; the higher-level jewel takes precedence. |
| Name | Description |
|---|---|
| Opal Lv. 9 Sealed | <Base effect>; Paralysis/ Shock/ Pull/ Fear/ Silence Resistance +35%; Knockback/ Knockdown Resistance +5%; Max HP/ MP +1500; MP Recovery Rate +35; PvE damage +1%; <Active skill>; Opal - Special Property; Buff: Grants immunity to debuffs/ anomalies.; Duration: 25 sec.; <Compounding>; Materials: Identical jewels and jewelry boxes; In case of failure, the current level remains the same, but materials disappear.; Note!; Effects of two identical jewels do not stack; the higher-level jewel takes precedence. |
| Opal Lv. 10 Sealed | <Base effect>; Paralysis/ Shock/ Pull/ Fear/ Silence Resistance +40%; Knockback/ Knockdown Resistance +15%; Max HP/ MP +3000; MP Recovery Rate +40; PvE damage +3%; <Active skill>; Opal - Special Property; Buff: Grants immunity to debuffs/ anomalies.; Duration: 25 sec.; Note!; Effects of two identical jewels do not stack; the higher-level jewel takes precedence. |
| Name | Description |
|---|---|
| Amber Lv. 9 Sealed | <Base effect>; Acquired XP/ SP +7%; Bonus damage to dragon bosses +5%; AoE Skill Damage +3%; Damage limit break 500; <Special effect>; Amber - Special Imprisonment; Debuff: Blocks the enemy's additional attack damage when hit.; Trigger rate: 5%; Duration: 10 sec.; <Active skill>; Deals 5000 of fixed damage.; (Ignores barriers/ CP.); P./ M. Def. -20%; With a 50% chance, removes debuffs and anomalies.; P./ M. Def. -25%; <Compounding>; Materials: Identical jewels and jewelry boxes; In case of failure, the current level remains the same, but materials disappear.; Note!; Effects of two identical jewels do not stack; the higher-level jewel takes precedence. |
| Amber Lv. 10 Sealed | <Base effect>; Acquired XP/ SP +10%; Bonus damage to dragon bosses +5%; AoE Skill Damage +7%; Damage limit break 1000; <Special effect>; Amber - Special Imprisonment; Debuff: Blocks the enemy's additional attack damage when hit.; Trigger rate: 5%; Duration: 10 sec.; <Active skill>; Deals 7000 of fixed damage.; (Ignores barriers/ CP.); P./ M. Def. -30%; With a 50% chance, removes debuffs and anomalies.; P./ M. Def. -30%; Note!; Effects of two identical jewels do not stack; the higher-level jewel takes precedence. |

### Legion Cloak

- ⬜ The existing Aden Cloak has been replaced with the Legion Cloak Sealed
- ⬜ All existing Aden Cloaks have been replaced with Legion Cloaks
- ⬜ Equipping the Legion Cloak grants the following effects depending on its enchantment level:

| Name | Description |
|---|---|
| Legion Cloak | P./ M. Atk. +3%; Skill Critical Rate +2%; Skill Critical Damage +2%; Skill Power +1%; Damage +1%; AoE Skill Damage +1%; Acquired XP/ SP +35% |
| +1 Legion Cloak | P./ M. Atk. +5%; Skill Critical Rate +4%; Skill Critical Damage +4%; Skill Power +2%; Damage +2%; AoE Skill Damage +1.5%; Acquired XP/ SP +40% |
| +2 Legion Cloak | P./ M. Atk. +7%; Skill Critical Rate +6%; Skill Critical Damage +6%; Skill Power +3%; Damage +3%; AoE Skill Damage +2%; Acquired XP/ SP +45% |
| +3 Legion Cloak | P./ M. Atk. +10%; Skill Critical Rate +9%; Skill Critical Damage +9%; Skill Power +5%; Damage +5%; AoE Skill Damage +3%; Acquired XP/ SP +50% |
| +4 Legion Cloak | P./ M. Atk. +15%; Skill Critical Rate +12%; Skill Critical Damage +12%; Skill Power +7%; Damage +7%; AoE Skill Damage +4%; Acquired XP/ SP +55% |
| +5 Legion Cloak | P./ M. Atk. +20%; Skill Critical Rate +15%; Skill Critical Damage +15%; Skill Power +10%; Damage +10%; AoE Skill Damage +5%; Acquired XP/ SP +60% |

- ⬜ The cloak's appearance is not displayed for Samurai, Assassin or High Elf characters
- ⬜ The cloak can be enchanted up to +5 using a Scroll: Enchant Legion Cloak
- ⬜ All existing Scrolls: Enchant Aden Cloak have been replaced with Scrolls: Enchant Legion Cloak

### New Dolls

- ⬜ The Legate of Darkness Kain Doll has been added
- ⬜ It cannot be obtained through doll compounding and is available only from some coupons

| Name | Description |
|---|---|
| Legate of Darkness Kain Doll - Common | P./ M. Atk. +100; Imprisonment Atk. Rate +1%; Knockback/ Knockdown Resistance +0.5%; Acquired XP/ SP +2%; Note!; Acquisition: Reward for the ross-server war; Cannot be obtained through doll compounding. |
| Legate of Darkness Kain Doll - Enhanced | P./ M. Atk. +200; Imprisonment Atk. Rate +3%; Knockback/ Knockdown Resistance +1.5%; Acquired XP/ SP +4%; Note!; Acquisition: Reward for the ross-server war; Cannot be obtained through doll compounding. |
| Legate of Darkness Kain Doll - Superior | P./ M. Atk. +300; Imprisonment Atk. Rate +5%; Knockback/ Knockdown Resistance +2.5%; Acquired XP/ SP +6%; Note!; Acquisition: Reward for the ross-server war; Cannot be obtained through doll compounding. |
| Legate of Darkness Kain Doll - Rare | P./ M. Atk. +800; Imprisonment Atk. Rate +10%; Knockback/ Knockdown Resistance +5%; Acquired XP/ SP +8%; Note!; Acquisition: Reward for the ross-server war; Cannot be obtained through doll compounding. |
| Legate of Darkness Kain Doll - Heroic | P./ M. Atk. +1500; Imprisonment Atk. Rate +15%; Knockback/ Knockdown Resistance +7.5%; Acquired XP/ SP +12%; Note!; Acquisition: Reward for the ross-server war; Cannot be obtained through doll compounding. |
| Legate of Darkness Kain Doll - Legendary | P./ M. Atk. +3000; Imprisonment Atk. Rate +20%; Knockback/ Knockdown Resistance +10%; Acquired XP/ SP +20%; Note!; Acquisition: Reward for the ross-server war; Cannot be obtained through doll compounding. |

- ⬜ The Tempest Doll has been added
- ⬜ It can be obtained through doll compounding or from some coupons

| Name | Description |
|---|---|
| Tempest Doll - Enhanced | P./ M. Atk. +500; Atk. Spd./ Casting Spd. +50; Skill Critical Damage +40; AoE Skill Damage +1% |
| Tempest Doll - Superior | P./ M. Atk. +1000; Atk. Spd./ Casting Spd. +100; Skill Critical Damage +80; AoE Skill Damage +2%; P./ M. Skill Cooldown -1% |
| Tempest Doll - Rare | P./ M. Atk. +1500; Atk. Spd./ Casting Spd. +150; Skill Critical Damage +120; AoE Skill Damage +3%; P./ M. Skill Cooldown -2%; Acquired XP/ SP +1% |
| Tempest Doll - Heroic | P./ M. Atk. +2000; Atk. Spd./ Casting Spd. +200; Skill Critical Damage +160; AoE Skill Damage +5%; P./ M. Skill Cooldown -3%; Acquired XP/ SP +3%; Knockback/ Knockdown Resistance +5%; Atk. Spd. breakthrough power 10%; Casting Spd. breakthrough power 10% |
| Tempest Doll - Legendary | P./ M. Atk. +2500; Atk. Spd./ Casting Spd. +250; Skill Critical Damage +220; AoE Skill Damage +7%; P./ M. Skill Cooldown -4%; Acquired XP/ SP +5%; Knockback/ Knockdown Resistance +10%; Atk. Spd. breakthrough power 20%; Casting Spd. breakthrough power 20%; With a certain chance, summons Tempest Doll on attack. |
| Tempest Doll - Mythic | P./ M. Atk. +3000; Atk. Spd./ Casting Spd. +300; Skill Critical Damage +300; AoE Skill Damage +10%; P./ M. Skill Cooldown -5%; Acquired XP/ SP +7%; Knockback/ Knockdown Resistance +15%; Atk. Spd. breakthrough power 30%; Casting Spd. breakthrough power 30%; With a certain chance, summons Tempest Doll on attack. |
| +1 Tempest Doll - Mythic | P./ M. Atk. +3500; Atk. Spd./ Casting Spd. +330; Skill Critical Damage +330; AoE Skill Damage +11%; P./ M. Skill Cooldown -6%; Acquired XP/ SP +10%; Knockback/ Knockdown Resistance +16%; Atk. Spd. breakthrough power 35%; Casting Spd. breakthrough power 35%; With a certain chance, summons Tempest Doll on attack. |
| +2 Tempest Doll - Mythic | P./ M. Atk. +4000; Atk. Spd./ Casting Spd. +360; Skill Critical Damage +360; AoE Skill Damage +13%; P./ M. Skill Cooldown -7%; Acquired XP/ SP +15%; Knockback/ Knockdown Resistance +17%; Atk. Spd. breakthrough power 40%; Casting Spd. breakthrough power 40%; With a certain chance, summons Tempest Doll on attack. |
| +3 Tempest Doll - Mythic | P./ M. Atk. +5000; Atk. Spd./ Casting Spd. +400; Skill Critical Damage +400; AoE Skill Damage +15%; P./ M. Skill Cooldown -8%; Acquired XP/ SP +20%; Knockback/ Knockdown Resistance +18%; Atk. Spd. breakthrough power 50%; Casting Spd. breakthrough power 50%; With a certain chance, summons Tempest Doll on attack. |

- ⬜ New Doll Collections have been added

| Collection Name | Effect | 1st Doll | 2nd Doll | 3rd Doll |
|---|---|---|---|---|
| Paragon of Sincerity | P. Atk./M. Atk. +5 | Enhanced Mafia Boss Luciano Doll | Enhanced Dark Legate Kain Doll | |
| Paragon of Diligence | P. Atk./M. Atk. +10 | Superior Mafia Boss Luciano Doll | Superior Dark Legate Kain Doll | |
| King of Virtues | P. Atk./M. Atk. +20 | Heroic Mafia Boss Luciano Doll | Heroic Dark Legate Kain Doll | |
| Puppet | P. Atk./M. Atk. +30 | Legendary Dark Legate Kain Doll | Heroic Lilith Doll | Rare King Ignis Doll |

### Patterns [Eva]

- ⬜ The equipment effects of 6 Dye types have been improved for Lv. 26-30 Patterns

| Pattern Dye | Level | P. Atk. |  | P. Skill Critical Rate |  |
|---|---|---|---|---|---|
|  |  | Before | After | Before | After |
| STR Pattern Dye | 26 | 473 | 700 | 1,46% | 1,60% |
| STR Pattern Dye | 27 | 537 | 1000 | 1,60% | 1,90% |
| STR Pattern Dye | 28 | 602 | 1200 | 1,73% | 2,20% |
| STR Pattern Dye | 29 | 691 | 1600 | 1,86% | 2,50% |
| STR Pattern Dye | 30 | 755 | 1800 | 2,00% | 3,00% |
| Pattern Dye | Level | P. Atk. | P. Atk. | Chance of Receiving P. Skill Critical Damage | Chance of Receiving P. Skill Critical Damage |
| Pattern Dye | Level | Before | After | Before | After |
| DEX Pattern Dye | 26 | 125 | 150 | -2,58% | -2,60% |
| DEX Pattern Dye | 27 | 175 | 300 | -2,68% | -2,80% |
| DEX Pattern Dye | 28 | 225 | 450 | -2,78% | -3,00% |
| DEX Pattern Dye | 29 | 300 | 600 | -2,88% | -3,50% |
| DEX Pattern Dye | 30 | 375 | 750 | -3,00% | -4,00% |
| Pattern Dye | Level | P. Def. | P. Def. | Received P. Skill Critical Damage | Received P. Skill Critical Damage |
| Pattern Dye | Level | Before | After | Before | After |
| CON Pattern Dye | 26 | 553 | 800 | | |
| CON Pattern Dye | 27 | 621 | 1200 | -25 | -30 |
| CON Pattern Dye | 28 | 689 | 1500 | -50 | -60 |
| CON Pattern Dye | 29 | 782 | 2000 | -75 | -90 |
| CON Pattern Dye | 30 | 875 | 2500 | -100 | -120 |
| Pattern Dye | Level | M. Atk. | M. Atk. | M. Skill Critical Rate | M. Skill Critical Rate |
| Pattern Dye | Level | Before | After | Before | After |
| INT Pattern Dye | 26 | 473 | 700 | 1,46% | 1,60% |
| INT Pattern Dye | 27 | 537 | 1000 | 1,60% | 1,90% |
| INT Pattern Dye | 28 | 602 | 1200 | 1,73% | 2,20% |
| INT Pattern Dye | 29 | 691 | 1600 | 1,86% | 2,50% |
| INT Pattern Dye | 30 | 755 | 1800 | 2,00% | 3,00% |
| Pattern Dye | Level | M. Atk. | M. Atk. | Chance of Receiving M. Skill Critical Damage | Chance of Receiving M. Skill Critical Damage |
| Pattern Dye | Level | Before | After | Before | After |
| WIT Pattern Dye | 26 | 125 | 150 | -2,58% | -2,60% |
| WIT Pattern Dye | 27 | 175 | 300 | -2,68% | -2,80% |
| WIT Pattern Dye | 28 | 225 | 450 | -2,78% | -3,00% |
| WIT Pattern Dye | 29 | 300 | 600 | -2,88% | -3,50% |
| WIT Pattern Dye | 30 | 375 | 750 | -3,00% | -4,00% |
| Pattern Dye | Level | M. Def. | M. Def. | Received M. Skill Critical Damage | Received M. Skill Critical Damage |
| Pattern Dye | Level | Before | After | Before | After |
| MEN Pattern Dye | 26 | 553 | 800 | | |
| MEN Pattern Dye | 27 | 621 | 1200 | -25 | -30 |
| MEN Pattern Dye | 28 | 689 | 1500 | -50 | -60 |
| MEN Pattern Dye | 29 | 782 | 2000 | -75 | -90 |
| MEN Pattern Dye | 30 | 875 | 2500 | -100 | -120 |

### Light Spirit King Rumiel

- ⬜ A new Agathion has been added: Light Spirit King Rumiel Sealed
- ⬜ When the new Agathion is equipped in the main slot, it appears in its true form; when equipped in an auxiliary slot, it appears in the form of an elemental spirit
- ⬜ The Agathion can be created by compounding the Agathion of Joy

| Materials | Success rate | Result |
|---|---|---|
| Adenax1 000 000 000; +10Agathion JoySealedx1; +10Agathion JoySealedx1 | 6% | Light Spirit King RumielSealedx1Success; +10Agathion JoySealedx1Failure |
| Adenax5 000 000; +10Agathion JoySealedx1; Transcendent Upgrade Stonex1 | 0.3% | Light Spirit King RumielSealedx1Success; +10Agathion JoySealedx1Failure |
| Adenax5 000 000; +10Agathion JoySealedx1; Transcendent Upgrade StoneSealedx1 | 0.3% | Light Spirit King RumielSealedx1Success; +10Agathion JoySealedx1Failure |

### New Agathion Effects

- ⬜ The Agathion can be enchanted up to +5 using a Scroll: Enchant Ornaments Sealed
- ⬜ The enchantment rates can be viewed on the Agathion page under the Bonuses

| Name | Description |
|---|---|
| Light Spirit King Rumiel | Max HP/ MP/ CP +17%; Max HP/ MP/ CP +2000; PvE damage bonus +3%; Acquired XP/ SP +45%; Shining Restoration; Instant effect: Recovers 3000 HP when hit.; Trigger rate: 1%; Trigger cooldown: 50 sec. |
| +1 Light Spirit King Rumiel | Max HP/ MP/ CP +19%; Max HP/ MP/ CP +4000; PvE damage bonus +5%; Acquired XP/ SP +55%; Shining Restoration; Instant effect: Recovers 4000 HP when hit.; Trigger rate: 1.5%; Trigger cooldown: 48 sec. |
| +2 Light Spirit King Rumiel | Max HP/ MP/ CP +21%; Max HP/ MP/ CP +6000; PvE damage bonus +7%; Acquired XP/ SP +65%; Shining Restoration; Instant effect: Recovers 7000 HP when hit.; Trigger rate: 2%; Trigger cooldown: 46 sec. |
| +3 Light Spirit King Rumiel | Max HP/ MP/ CP +23%; Max HP/ MP/ CP +8000; PvE damage bonus +9%; Acquired XP/ SP +75%; Shining Restoration; Instant effect: Recovers 10,000 HP when hit.; Trigger rate: 2.5%; Trigger cooldown: 44 sec. |
| +4 Light Spirit King Rumiel | Max HP/ MP/ CP +25%; Max HP/ MP/ CP +10,000; PvE damage bonus +12%; Acquired XP/ SP +85%; Shining Restoration; Instant effect: Recovers 15,000 HP when hit.; Trigger rate: 3%; Trigger cooldown: 42 sec. |
| +5 Light Spirit King Rumiel | Max HP/ MP/ CP +27%; Max HP/ MP/ CP +12,000; PvE damage bonus +15%; Acquired XP/ SP +100%; Shining Restoration; Instant effect: Recovers 20,000 HP when hit.; Trigger rate: 4%; Trigger cooldown: 40 sec. |

### Spirit King Agathions

- ⬜ The stats of certain Spirit King Agathions have been improved

**Earth Spirit King Petram**

| Changed | Before | After |
|---|---|---|
| Earthly Defense | Duration: 5 sec. | Duration: 10 sec. |

- ⬜ A new stat has been added to Ignis, King of Fire Spirits

**Fire Spirit King Ignis**

| Added Stat | Level | Stat Value |
|---|---|---|
| AoE Skill Damage | 0 | 3% |
| AoE Skill Damage | 1 | 5% |
| AoE Skill Damage | 2 | 7% |
| AoE Skill Damage | 3 | 9% |
| AoE Skill Damage | 4 | 12% |
| AoE Skill Damage | 5 | 15% |

### Transcendent Talisman of Hellbound

- ⬜ A new item has been added: Transcendent Talisman of Hellbound
- ⬜ It can be obtained with a certain chance through compounding using either 2 Lv. 10 Hellbound Talismans or an Greater Upgrade Stone as materials

| Synthesis Result | Material Items | Compounding Fee `[Essence]` | Compounding Fee `[Special]` |
|---|---|---|---|
| Transcendent Talisman of Hellbound | Greater Upgrade Stone | 7,000,000 Adena | 1,500,000 Adena |
| Transcendent Talisman of Hellbound | Talisman of Hellbound Lv. 10 | 500,000,000 Adena | 100,000,000 Adena |

- ⬜ The Transcendent Hellbound Talisman can be sold through World Trade (Adena/L-Coins)
- ⬜ The stats of the Transcendent Hellbound Talisman at each enchantment level are shown below

| Name | Description |
|---|---|
| Transcendent Talisman of Hellbound | A talisman imbued with the power of Hellbound.; Max HP +7000; P. Atk. +1000; M. Atk. +1000; P. Def. +2000; M. Def. +2000; Atk. Spd. +200; Casting Spd. +200; Speed +10; P. Accuracy +10; M. Accuracy +10; Received PvP damage -20%; PvE damage bonus +4%; Acquired XP/ SP +25%; Debuff/ Anomaly Resistance +10%; All received Critical Damage -12%; Enhanced Body 5%; Knockback/ Knockdown Atk. Rate +5%; Knockback/ Knockdown Resistance +5%; Special effect; Hell Lightning; Attacks a single target.; Unleashes a black lightning at the target.; Fixed damage: 6000 (ignores barriers/ CP); Trigger cooldown: 300 sec. |
| +1 Transcendent Talisman of Hellbound | A talisman imbued with the power of Hellbound.; Max HP +9000; P. Atk. +1750; M. Atk. +1750; P. Def. +3000; M. Def. +3000; Atk. Spd. +200; Casting Spd. +200; Speed +10; P. Accuracy +10; M. Accuracy +10; Received PvP damage -20%; PvE damage bonus +5%; Acquired XP/ SP +30%; Debuff/ Anomaly Resistance +10%; All received Critical Damage -14%; Enhanced Body 10%; Knockback/ Knockdown Atk. Rate +7%; Knockback/ Knockdown Resistance +7%; Special effect; Hell Lightning; Attacks a single target.; Unleashes a black lightning at the target.; Fixed damage: 7000 (ignores barriers/ CP); Trigger cooldown: 300 sec. |
| +2 Transcendent Talisman of Hellbound | A talisman imbued with the power of Hellbound.; Max HP +11,000; P. Atk. +2500; M. Atk. +2500; P. Def. +4000; M. Def. +4000; Atk. Spd. +200; Casting Spd. +200; Speed +10; P. Accuracy +10; M. Accuracy +10; Received PvP damage -20%; PvE damage bonus +6%; Acquired XP/ SP +35%; Debuff/ Anomaly Resistance +10%; All received Critical Damage -16%; Enhanced Body 15%; Knockback/ Knockdown Atk. Rate +10%; Knockback/ Knockdown Resistance +10%; Special effect; Hell Lightning; Attacks a single target.; Unleashes a black lightning at the target.; Fixed damage: 8000 (ignores barriers/ CP); Trigger cooldown: 300 sec. |
| +3 Transcendent Talisman of Hellbound | A talisman imbued with the power of Hellbound.; Max HP +14,000; P. Atk. +3250; M. Atk. +3250; P. Def. +6000; M. Def. +6000; Atk. Spd. +200; Casting Spd. +200; Speed +10; P. Accuracy +10; M. Accuracy +10; Received PvP damage -20%; PvE damage bonus +7%; Acquired XP/ SP +40%; Debuff/ Anomaly Resistance +10%; All received Critical Damage -18%; Enhanced Body 20%; Knockback/ Knockdown Atk. Rate +12%; Knockback/ Knockdown Resistance +12%; Special effect; Hell Lightning; Attacks a single target.; Unleashes a black lightning at the target.; Fixed damage: 9000 (ignores barriers/ CP); Trigger cooldown: 300 sec. |
| +4 Transcendent Talisman of Hellbound | A talisman imbued with the power of Hellbound.; Max HP +17,000; P. Atk. +4000; M. Atk. +4000; P. Def. +8000; M. Def. +8000; Atk. Spd. +200; Casting Spd. +200; Speed +10; P. Accuracy +10; M. Accuracy +10; Received PvP damage -20%; PvE damage bonus +8%; Acquired XP/ SP +45%; Debuff/ Anomaly Resistance +10%; All received Critical Damage -20%; Enhanced Body 25%; Knockback/ Knockdown Atk. Rate +15%; Knockback/ Knockdown Resistance +15%; Special effect; Hell Lightning; Attacks a single target.; Unleashes a black lightning at the target.; Fixed damage: 10,000 (ignores barriers/ CP); Trigger cooldown: 300 sec. |
| +5 Transcendent Talisman of Hellbound | A talisman imbued with the power of Hellbound.; Max HP +20,000; P. Atk. +5000; M. Atk. +5000; P. Def. +10,000; M. Def. +10,000; Atk. Spd. +200; Casting Spd. +200; Speed +10; P. Accuracy +10; M. Accuracy +10; Received PvP damage -20%; PvE damage bonus +10%; Acquired XP/ SP +50%; Debuff/ Anomaly Resistance +10%; All received Critical Damage -22%; Enhanced Body 30%; Knockback/ Knockdown Atk. Rate +20%; Knockback/ Knockdown Resistance +20%; Special effect; Hell Lightning; Attacks a single target.; Unleashes a black lightning at the target.; Fixed damage: 15,000 (ignores barriers/ CP); Trigger cooldown: 300 sec. |

- ⬜ When attacking, Hell Lightning is triggered with a certain chance, dealing fixed damage that ignores the defensive barrier and CP. The 300 sec. trigger cooldown is reset
- ⬜ If two Incredible Hellbound Talismans are equipped at the same time, only the effect of the higher-level Talisman is applied
- ⬜ New Dragon Weapon types have been added to the Dragon Chest reward list
- ⬜ 7 weapon types: Two-handed Sword, Spear, Magic Blunt Weapon, Dual Swords, Firearm and Rapier
- ⬜ Each chest type can be obtained using a coupon
- ⬜ 7 Dragon Weapon types have been added to the exchange list for Purified Immortal Spheres
- ⬜ The items listed below have been added and can be obtained using a Dragon Weapon Chest Coupon
- ⬜ Switch between the tabs to view the chest contents
- ⬜ Two-handed Sword
- ⬜ Dual Swords
- ⬜ Spear
- ⬜ Axe
- ⬜ Firearms
- ⬜ Rapier
- ⬜ Magic Blunt

### Refined Crystal (Time-limited)

- ⬜ Refined Crystal (Time-limited) is now obsolete and can be exchanged for the items listed below
- ⬜ The exchange list differs by server
- ⬜ Essence

**Special**

| Item | Required |
|---|---|
| Summon Coupon: Doll (Common - Heroic) - 11-time (Time-limited) Sealed; x1 | Refined Crystal (Time-limited)x1 |
| Spirit Ore Sealed; x5 000 | Refined Crystal (Time-limited)x1 |
| Item | Required |
|---|---|
| Summon Coupon: Doll (Common - Heroic) - 11-time (Time-limited) Sealed; x1 | Refined Crystal (Time-limited)x1 |
| Spirit Ore Sealed; x10 000 | Refined Crystal (Time-limited)x1 |

### Armor Diagram (Time-limited)

- ⬜ Armor Diagram (Time-limited) Sealed is now obsolete and can be exchanged for the items listed below
- ⬜ The exchange list differs by server
- ⬜ Essence

**Special**

| Item | Required |
|---|---|
| Spirit Ore Sealed; x500 | Armor Diagram (Time-limited)Sealedx1 |
| Item | Required |
|---|---|
| Spirit Ore Sealed; x1 000 | Armor Diagram (Time-limited)Sealedx1 |

### Festival of Illusions Coins

- ⬜ Festival of Illusions Coin (Time-limited) Sealed, obtainable from the Festival of Illusion, has been replaced with Aden's Golden Coin Sealed. They can be exchanged for the items listed below
- ⬜ Essence

**Special**

| Item | Required |
|---|---|
| Aden's Golden Coin Sealed; x1 | Festival of Illusions Coin (Time-limited)Sealedx1; Adenax150 000 |
| Aden's Golden Coin Sealed; x1 | Festival of Illusions Coin (Time-limited)Sealedx20 |
| Item | Required |
|---|---|
| Aden's Golden Coin Sealed; x1 | Festival of Illusions Coin (Time-limited)Sealedx1; Adenax15 000 |
| Aden's Golden Coin Sealed; x1 | Festival of Illusions Coin (Time-limited)Sealedx20 |

### Aden's Golden Coins

- ⬜ The list of items available in exchange for Aden's Golden Coin Sealed
- ⬜ Essence

**Special**

| Item | Required |
|---|---|
| +5 ~ +7 Talisman of Aden Pack Sealed; x1 | Aden's Golden CoinSealedx500; Adenax20 000 000 |
| +5 ~ +7 Talisman of Eva Pack Sealed; x1 | Aden's Golden CoinSealedx500; Adenax25 000 000 |
| +5 ~ +7 Talisman of Speed Pack Sealed; x1 | Aden's Golden CoinSealedx500; Adenax25 000 000 |
| +5 ~ +7 Talisman of Authority Pack Sealed; x1 | Aden's Golden CoinSealedx500; Adenax25 000 000 |
| +5 ~ +9 Boss Weapon Coupon Pack (Sealed) Sealed; x1 | Aden's Golden CoinSealedx3 000; Adenax50 000 000 |
| Package: Doll Summon Coupon - Mafia Leader Luciano (Superior - Legendary) Sealed; x1 | Aden's Golden CoinSealedx2 500 |
| Master's Collection Mark Coupon Sealed; x20 | Aden's Golden CoinSealedx20; Adenax200 000 |
| Dye Booster Sealed; x1 | Aden's Golden CoinSealedx2; Adenax200 000 |
| Aden's Treasure Chest Sealed; x1 | Aden's Golden CoinSealedx250; Adenax2 000 000 |
| Item | Required |
|---|---|
| +5 ~ +7 Talisman of Aden Pack Sealed; x1 | Aden's Golden CoinSealedx250; Adenax5 000 000 |
| +5 ~ +7 Talisman of Eva Pack Sealed; x1 | Aden's Golden CoinSealedx500; Adenax10 000 000 |
| +5 ~ +7 Talisman of Speed Pack Sealed; x1 | Aden's Golden CoinSealedx500; Adenax10 000 000 |
| +5 ~ +7 Talisman of Authority Pack Sealed; x1 | Aden's Golden CoinSealedx500; Adenax10 000 000 |
| +5 ~ +9 Boss Weapon Coupon Pack (Sealed) Sealed; x1 | Aden's Golden CoinSealedx3 000; Adenax20 000 000 |
| Package: Doll Summon Coupon - Mafia Leader Luciano (Superior - Legendary) Sealed; x1 | Aden's Golden CoinSealedx2 500 |
| Master's Collection Mark Coupon Sealed; x20 | Aden's Golden CoinSealedx20; Adenax200 000 |
| Aden's Treasure Chest Sealed; x1 | Aden's Golden CoinSealedx250; Adenax500 000 |

### Other Items

- ⬜ Enchant Scrolls for Eva's and Shilen's Earrings, Sayha's and Pa'agrio's Rings and Einhasad's Necklace are no longer used. They will be automatically replaced on the update day:
- ⬜ Scroll: Enchant Accessory Not used. to Scroll: Enchant Ornaments Sealed
- ⬜ Infinite Quivers (No-grade-A-grade) and Elemental Orbs (No-grade-A-grade) have been consolidated into single items: Infinite Quiver and Elemental Orb, respectively
- ⬜ Previously, Infinite Quivers and Elemental Orbs of each grade were issued as the character progressed. They will now be issued once as the new consolidated items when first required
- ⬜ Items subject to consolidation that are stored in a character's inventory or private warehouse have been replaced with the new consolidated items and moved to the private warehouse 
- ⬜ Regardless of the grade and quantity of the old items, the character will receive one new item of each type
- ⬜ If the character had both Infinite Quivers and Elemental Orbs, they will receive 1 new Infinite Quiver and 1 new Elemental Orb
- ⬜ If the character had either Infinite Quivers or Elemental Orbs, they will receive 1 new item of the corresponding type: either a quiver or an orb
- ⬜ Infinite Quivers (No-grade-A-grade) and Elemental Orbs (No-grade-A-grade), previously available from Grocery Stores, have also been consolidated into single items

## Hunting Zones

### Special Hunting Zones

- ⬜ A new hunting zone has been added to the Ancient Ruins: Storm Ruins

| Entry Method | Special Hunting Zones menu |
|---|---|
| Entry Level | Lv. 80 and above |
| Available Time | 4 hours / extendable up to 16 hours |
| PvP | Availability |
| Upon Death | Move to Crow Village, Giran or Aden |

- ⬜ Upon entering the Ancient Ruins, the character arrives in a waiting hall, which is considered a PvE zone
- ⬜ There are 4 entrances to hunting zones: Dragon Valley, Frost Lord's Castle, Vulcan's Furnace and Storm Ruins. Characters may use any entrance
- ⬜ Hunting zones can be entered either through the entrances or through teleport NPCs standing nearby
- ✅ At 20:00, the hunting zone where the Raid Boss will appear is selected. The entrance to that zone receives a special visual effect *(client)*
- ⬜ On Mondays, Tuesdays, Wednesdays and Thursdays, the boss appears with a certain chance at 22:00 and disappears at 00:00
- ⬜ The monsters inhabiting Storm Ruins are listed below

| Location | Monster Name | Level |
|---|---|---|
| Research Area 1 | Royal Storm Knight | 95 |
| Research Area 1 | Royal Storm Warrior | 95 |
| Research Area 1 | Royal Storm Archer | 95 |
| Research Area 1 | Royal Storm Sentinel Area Watcher | 95 |
| Research Areas 2-5 | Storm Knight | 94 |
| Research Areas 2-5 | Storm Warrior | 94 |
| Research Areas 2-5 | Storm Archer | 94 |
| Research Areas 2-5 | Storm Sentinel Area Watcher | 94 |

- ⬜ The following boss appears during the raid in Storm Ruins:

| Location | Boss Name | Level |
|---|---|---|
| Research Areas 2-5 | Tempest Storm Executioner | 95 |

- ⬜ When Tempest's HP falls below a certain value, it flies upward and lands in a random area
- ⬜ Tempest relocates twice. After the final relocation, it has a certain chance to appear in Research Area 1 as Storm Judge

| Location | Boss Name | Level |
|---|---|---|
| Research Area 1 | Tempest Storm Judge | 95 |

- ⬜ The more times Tempest relocates, the stronger it becomes, its skill casting time decreases and new skills become available
- ⬜ Defeat the boss to receive certain rewards. Follow the links in the tables above to view the drops

### Fafurion's Nest [Samurai]

- ⬜ On Samurai servers, the Fafurion's Nest world instance opens every Sunday at 19:00

| World Special Hunting Zones | Fafurion's Nest |
|---|---|
| Entry Level | Lv. 88 and above |
| Entry Time | Every Sunday, 19:00-19:05 |
| Number of Participants | 1-50 participants |
| Re-entry | Bound when the zone begins |

- ⬜ Fafurion's Nest can be entered either through the notification interface that appears when entry opens or through Special Hunting Zones to World Zone
- ⬜ At 19:05, randomly matched participants enter the zone
- ⬜ If there are still not enough characters in the waiting hall, speak with Lionel Hunter to either begin the zone or leave it
- ⬜ Each time the boss loses 10% HP, characters dealing damage to it receive the temporary (3-day) item Dragon Rune [Sealed] Lv. 1-10
- ⬜ Defeating the Emerald Dragon and Blue Water Dragon, which appear after attacking Fafurion's Guard Stone, grants the following item based on damage dealt to Fafurion: Fafurion Descendant's Treasure Chest [Sealed]
- ⬜ During the Fafurion raid, the following final blow/participation rewards can be obtained based on the boss's remaining HP:

| HP Percentage | Reward Recipient | Reward | Qty. |
|---|---|---|---|
| 70% | Character who lands the final blow | Lucky Chest: 1 Billion [Sealed] | 1 |
| 70% | Contribution Rank: 1-40 | Fafurion's Treasure Chest [Sealed] | 1 |
| 40% | Character who lands the final blow | Lucky Chest: 1 Billion [Sealed] | 1 |
| 40% | Contribution Rank: 1-40 | Fafurion's Treasure Chest [Sealed] | 2 |
| 0% | Character who lands the final blow | Lucky Chest: 2 Billion [Sealed] | 1 |
| 0% | All characters | Shining Fafurion's Treasure Chest [Sealed] | 1 |

- ⬜ The rewards are the same as on the existing Eva server
- ⬜ A weekly quest that can be completed in Fafurion's Nest has been added

| Name | Reward |
|---|---|
| Water Dragon Expedition | Red Lantern (Time-limited) [Sealed] x350 |

- ⬜ Participate in clearing Fafurion's Nest and speak with Lionel Hunter to receive the reward

### Cyrax Temple [Samurai]

- ⬜ On Samurai server, the Cyrax Temple world instance opens daily at 22:30

| Entry Level | Lv. 88 and above |
|---|---|
| Entry Time | Daily, 22:30-22:35 |
| Number of Participants | 5 |
| Re-entry | Bound when the zone begins |
| Reset Time | Daily at 06:30 |

- ⬜ Cyrax Temple can be entered either through the notification interface that appears when entry opens or through Special Hunting Zones to World Zone
- ⬜ After entry, 5 characters are randomly matched in the waiting hall and the zone begins
- ⬜ If there are still not enough characters in the waiting hall when the entry period ends, speak with Minon to either begin the zone or leave it
- ⬜ If the 5 matched characters form a party, all of them receive a party buff
- ⬜ After the zone begins, certain sealed NPCs are unsealed every 2 minutes and can then be attacked
- ⬜ If the unsealed monsters are defeated in under 2 minutes, the next monsters are unsealed immediately
- ⬜ After all monsters are defeated, they recover their strength up to 2 times and the number of unsealed monsters increases
- ⬜ When all monsters have been defeated or 10 minutes have passed, Cyrax, Fafurion's High Priest, appears, along with an Emerald Dragon Servant or Blue Water Dragon Servant with a certain chance
- ⬜ The more monsters that were unsealed, the higher the chance for the Emerald Dragon Servant and Blue Water Dragon Servant to appear
- ⬜ When Cyrax, Fafurion's High Priest, is defeated, a Temple Treasure Chest appears
- ⬜ A Cyrax High Priest's Treasure Chest [Sealed] can be obtained from the Cyrax Temple Treasure Chest
- ⬜ One new daily mission completed in Cyrax Temple has been added
- ⬜ Opening a Cyrax High Priest's Treasure Chest (Time-limited) [Sealed] grants the following items

| Available Items | Available Items | Available Items | Available Items | Available Items |
|---|---|---|---|---|
| Selected Jewel Coupon `[Sealed]` x1 | Selected Jewel Coupon `[Sealed]` x5 | Selected Jewel Coupon `[Sealed]` x10 | Selected Jewel Coupon `[Sealed]` x50 | Selected Jewel Coupon `[Sealed]` x100 |
| Additional Available Items | Additional Available Items | Additional Available Items | Additional Available Items | Additional Available Items |
| Greater Upgrade Stone `[Sealed]` x1 | Heroic Spellbook Coupon `[Sealed]` x1 | Venir's Talisman Fragment x2 | Venir's Talisman Fragment x5 | Venir's Talisman Fragment x10 |
| Venir's Talisman Fragment x20 | Venir's Talisman Fragment Pack (100 pcs.) `[Sealed]` x1 | Venir's Talisman Fragment Pack (1,000 pcs.) `[Sealed]` x1 | Selected Jewel Coupon x2 | Selected Jewel Coupon x5 |
| Selected Jewel Coupon x10 | Selected Jewel Coupon x50 | Selected Jewel Coupon x100 | | |

- ⬜ Defeating the Emerald Dragon Servant and Blue Water Dragon Servant grants a Dragon Temple Treasure Chest
- ⬜ After successfully fighting Cyrax, a Dragon Servant Chest [Sealed] can be obtained from the Dragon Temple Treasure Chest
- ⬜ Opening a Dragon Servant Chest [Sealed] grants the following items

| Available Items | Available Items | Available Items | Available Items | Available Items |
|---|---|---|---|---|
| 500,000 Adena | 100 Million Adena Pack `[Sealed]` x1 | 500 Million Adena Pack `[Sealed]` x1 | 1 Billion Adena Pack `[Sealed]` x1 | 2 Billion Adena Pack `[Sealed]` x1 |

- ⬜ Rewards obtainable from the Cyrax boss have been added

| Reward List | Reward List | Reward List |
|---|---|---|
| Heroic Spellbook Coupon [Sealed] | Scroll: Enchant Rare Accessories | Greater Upgrade Stone |
| Jewelry Box Lv. 5 | Jewelry Box Lv. 4 | Armor Diagram Pack |
| Scroll of Blessing - Special | | |

- ⬜ Rewards are distributed through the Raid Auction
- ⬜ All dropped rewards are tradable. Items obtained using a Heroic Spellbook Coupon [Sealed], Lv. 4-5 Jewels, or an Armor Diagram Pack are not tradable
- ⬜ The Wolfment zone has been removed

### Pagan Temple

- ⬜ A new Command Channel instance has been added: Pagan Temple
- ⬜ Entry is available through Dungeon Manager Erdo in Aden

| Instance Zone | Pagan Temple |
|---|---|
| Entry Level | Lv. 90 and above |
| Entry Requirements | Command Channel of 20-100 players |
| Entry Limit | Once per week |
| Reset | Every Wednesday at 06:30 |

- ⬜ No EXP penalty is applied upon death
- ⬜ After entering the instance, the character is moved to the Waiting Hall
- ⬜ The monsters that appear in the zone are listed below

| Location | Level | Monster Name |
|---|---|---|
| Waiting Hall Entrance | 91 | Old Aristocrat's Soldier |
| Waiting Hall Entrance | 91 | Royal Archon |
| Waiting Hall Entrance | 91 | Forgotten Sacrifice |
| Waiting Hall (Inner Area) | 91 | Ritual Sacrifice |
| Waiting Hall (Inner Area) | 91 | Solemn Servitor |
| Waiting Hall (Inner Area) | 91 | Ritual Offering |
| Waiting Hall (Inner Area) | 91 | Andreas' Praetorian |
| Chapel | 91 | Triol's Fanatic |
| Chapel | 91 | Suffering Fanatic |
| Chapel | 91 | Triol's High Priest |
| Chapel | 91 | Priest's Guard Warrior |
| Chapel | 91 | Andreas' Praetorian |
| Triol's Altar | 90 | Andreas' Acolyte |
| Triol's Altar | 90 | Andreas van Halter |

- ⬜ Defeating Andreas Praetorians in the Waiting Hall opens the door to the Chapel at random
- ⬜ After defeating Andreas Praetorians in the Chapel, the boss appears. Speak with Ezra and Ellie to move to Triol's Altar
- ⬜ The Andreas van Halter raid has a 30-minute time limit. If it fails, it can be attempted again
- ⬜ Defeat Andreas van Halter Seeress to receive certain rewards. Click the boss name to view the drops

| Desc | Lv. | HP | XP; Skill Points(SP) |
|---|---|---|---|
| Andreas van HalterSeeress | 90 | 4 185 000 000 | 0; 0 |

### Battle with Kain

- ⬜ The Frintezza Raid has ended, and the Battle with Kain has begun
- ⬜ Entry is available through Erdo, the dungeon manager in Aden

| Special Hunting Zones | Dark Fortress |
|---|---|
| Entry Requirements | Lv. 85 and above |
| Number of Participants | 2-100 characters |
| Restriction | Once per week per account |

- ⬜ Boss Kain van Halter charges distant targets and uses skills with different attack patterns
- ⬜ The dungeon is bound to the character after entering the instance and defeating Dark Lord Kain van Halter
- ⬜ To complete the quest, speak with Erdo, who appears after the boss is defeated
- ⬜ On Samurai server, the boss currently has only one phase. A second phase will be added in the next update
- ⬜ Defeating Kain van Halter grants various rewards with a certain chance

**Click the boss name to view its drops**

| Desc | Lv. | HP | XP; Skill Points(SP) |
|---|---|---|---|
| Kain van HalterDark Sovereign | 89 | 337 007 250 | 0; 0 |

### Raid Bosses

- ⬜ The defensive capabilities of bosses in the Ancient Ruins raid have been increased

| Raid Type | Affected Bosses |
|---|---|
| Ancient Ruins Bosses | Behemoth Antharas' Avatar |
| Ancient Ruins Bosses | Glakias Frost Lord |
| Ancient Ruins Bosses | Vulcan Furnace Destroyer |
| Empowered Ancient Ruins Bosses | Ultimate Behemoth Antharas' Avatar |
| Empowered Ancient Ruins Bosses | Glakias Dreadful Frost Lord |
| Empowered Ancient Ruins Bosses | Vulcan Enraged Furnace Destroyer |

- ⬜ Red Lanterns are no longer granted based on the boss's HP during the Antharas and Valakas raids
- ⬜ New Legendary Spellbooks for Overwhelming Power: Master and Excessive Charge: Master have been added to the drop lists of the bosses below

| Bosses |
|---|
| Enraged Kelbim |
| Bloody Prophet Andreas van Halter |
| Enraged Furnace Destroyer Vulcan |
| Ares |

### Elite Sel Mahum Barracks

- ⬜ A new area has been added: Elite Sel Mahum Barracks
- ⬜ The new area can be reached through the Teleport interface
- ⬜ The monsters listed below appear in the Elite Sel Mahum Barracks

| Monsters | Monsters |
|---|---|
| Elite Sel Mahum Elder | Elite Sel Mahum Knight |
| Elite Sel Mahum Shooter | Elite Sel Mahum Fighter |
| Troop Knight | Troop Bowman |

- ⬜ The Kuka and Jisra raid has been removed and replaced with the Elite Sel Mahum Barracks zone
- ⬜ The EXP granted by Sel Mahum Camp monsters has been increased
- ⬜ When a Lv. 88 or higher character attacks monsters in the Sel Mahum Camp field zone, an Elite Sel Mahum Thief has a certain chance to appear
- ⬜ Monster rewards in the field zone have been reorganized. The following items can now be obtained by defeating them:

| Available Items | Available Items |
|---|---|
| Package: Sealed Collection Book | Essence; Doll Summon Coupon `[Sealed]` - 1 Time; Special; Doll Summon Coupon (Common-Rare) `[Sealed]` - 1 Time |

- ⬜ The following items can be obtained by defeating monsters in the new Barracks area:

| Available Items | Available Items |
|---|---|
| Package: Sealed Collection Book | Essence; Doll Summon Coupon `[Sealed]` - 1 Time; Special; Doll Summon Coupon (Common-Rare) `[Sealed]` - 1 Time |
| Hunter's Armor | Aden Soul Crystal Lv. 1 - Weapon/Armor |

### Giant's Cave

- ⬜ The difficulty of Giant's Cave has been increased, along with the EXP earned there
- ⬜ A new zone has been added to the teleport list

| Added Zone | Added Zone |
|---|---|
| Since a new zone has been added to Teleport, 2 destinations have been removed from the Teleport Device list at the entrance to Giant's Cave. | Giant's Cave, Lower Level |
| Before | After |
|---|---|
| East Entrance | No Changes |
| Southeast Entrance | No Changes |
| South Entrance | No Changes |
| Eastern Inner Area | Removed |
| Southern Inner Area | Removed |

- ⬜ Monsters have been added to the depths of Giant's Cave

| Giant's Cave Depths |  |
|---|---|
| Baron's Overlord Templar | Evolved Lesser Giant Commander |

- ⬜ Certain quests related to Giant's Cave have been removed. The removed quests are listed below

| Quest Name | Quest Name |
|---|---|
| Evolution of Giants 1 | Evolution of Giants 2 |
| Evolution of Giants 3 | Evolution of Giants 4 |
| Evolution of Giants 5 |  |

- ⬜ If a character was progressing through one of these quests, that progress will be deleted. The character can immediately accept the quest Fairy-Occupied Windmill Hill 1
- ⬜ The stats of Giant's Cave monsters appearing in the Training Dungeon have been improved
- ⬜ As the difficulty of monsters on the lower floor of Giant's Cave has changed, their rewards have been adjusted accordingly
- ⬜ Target monsters, including both Human and Giant monsters, now continuously spawn around the entrance to Giant's Cave

| Monster List |
|---|
| Giant Binder, Lesser Giant Warrior, Lesser Giant Archer, Lesser Giant Mage, Lesser Warrior, Lesser Archer, Lesser Mage, Lesser Hunter, Evolved Lesser Giant Mercenary, Evolved Lesser Giant Commander, Evolved Lesser Giant Tetrarch, Evolved Lesser Giant Marksman, Baron's Warrior, Baron's Templar, Baron's Ranger, Baron's Bruiser, Baron's High Shaman, Evolved Lesser Giant Overlord, Evolved Lesser Giant Commander, Baron High Shaman's Templar |

### Monster Invasion

- ⬜ The Monster Invasion area on Samurai server is now the same as on the other servers

| Recommended Level | Hunting Zones |
|---|---|
| 87-89 | Melat Lizardmen Lands |
| 87-89 | Shifting Mirage |
| 88-90 | Tayga Camp |

- ✅ A visual effect has been added to the Invader Supply Chest to make its spawn status and location easier to identify *(client)*
- ⬜ When the Monster Invasion begins in Shifting Mirage, the passage leading to the Wasteland Oasis is now closed
- ⬜ The passage reopens when the Monster Invasion ends

### Training

- ⬜ New hunting zones have been added

| Recommended Level | Hunting Zone Name |
|---|---|
| 90 | Varka Silenos Fortress |
| 93 | Elite Sel Mahum Barracks |
| 90 | Fire Dragon Swamp (Mimir's Altar) |
| 93 | Fire Dragon Swamp (Nornil's Altar) |

- ⬜ All hunting zones for characters below Lv. 90 have been removed, except the Inner Bee Hive and Tower of Insolence, Floor 5
- ⬜ The removed zones are listed below

| Recommended Level | Hunting Zone Name |
|---|---|
| 77-79 | Lizardmen Valley |
| 77-79 | Cruma Tower, Floor 2 |
| 81-85 | Cruma Tower, Floor 3 |
| 85 | Sel Mahum Base |
| 85-87 | Orc Camp - Kera Barracks |
| 87-90 | Orc Camp - Turek Barracks |
| 85 | Giant's Cave Entrance |
| 85 | Tower of Insolence, Floor 1 |
| 86 | Tower of Insolence, Floor 2 |
| 87 | Tower of Insolence, Floor 3 |
| 88 | Tower of Insolence, Floor 4 |
| 77-79 | Bee Hive |

- ⬜ The Training Dungeon boss is now called Minore Swordsman of Ordeal
- ⬜ Baron's Overlord no longer appears in the Inner Giant's Cave

### Other Hunting Zone Changes

- ⬜ The stats of the boss Giant Orc Deraka Filled with Strange Magic have been improved
- ⬜ The HP of the Forest Crystal, which appears in the Forest of Competition on Samurai server, has been adjusted
- ⬜ Monster stats have been increased on Special servers in the Forest of Competition, Giran Harbor, Secret Mafia Hideout and during the Fortress Battle (Amad)
- ⬜ The world session zone Tower of Elmoreden is no longer available on Samurai server
- ✅ When targeting an NPC with an AoE Attack Resistance skill, the skill icon is now displayed *(client)*
- ⬜ Fixed an issue where the teleport destination in the Cemetery hunting zone was set incorrectly
- ⬜ After dying during Infernal Training in an Transcendent Instance Zone, players can now receive the Transcendent Skill again by speaking with the Grand Master
- ⬜ Fixed an issue where magic support effects were removed and EXP was reduced upon death in the training dungeons Fire Dragon Swamp 2 and 3
- ⬜ Rare armor no longer drops in the hunting zones listed below:

| Hunting Zones | Hunting Zones |
|---|---|
| Wasteland Oasis | Werewolf Camp |
| Inner Aden Royal Cemetery | Fairy-Occupied Lands |
| Varka Silenos Fortress | Lower Giant's Cave (busy area) |
| Sel Mahum Camp Barracks | Shadowlands |
| Horon's Bamboo Forest | Tower of Insolence, Floors 8-12 |
| Inner Frost Lord's Castle | Northern Dragon Valley |
| Vulcan's Furnace | Dark Stronghold |
| Kelbim Fortress | Pagan Temple |
| Ironheart Fortress [Essence] |  |

- ⬜ On Special servers, the following items have been removed from hunting zone drop lists:

| Removed Drops | Removed Drops |
|---|---|
| Package: +5 ~ +7 Ice Crystal Breastplate | Package: +5 ~ +7 Leather Leggings of Lightning |
| Package: +5 ~ +7 Ice Crystal Gaiters | Package: +5 ~ +7 Flaming Tunic |
| Package: +5 ~ +7 Leather Armor of Lightning | Package: +5 ~ +7 Flaming Stockings |

- ⬜ Celestial Armor has been added to the reward lists for defeating the following raids:

| Hunting Zones | Hunting Zones |
|---|---|
| Immortal Baium | Ares |
| Ultimate Behemoth | Ferion |
| Enraged Furnace Destroyer Vulcan | Chaotic Queen Ant |
| Dreadful Frost Lord Glakias | Chaotic Zaken |
| Beleth | Chaotic Core |
| Bloody Prophet Andreas van Halter | Chaotic Orfen |
| Enraged Kelbim |  |

- ⬜ The appearance of the Elite Sel Mahum Thief, which appears in the Sel Mahum Camp field zone, has been changed. Its balance and EXP reward have also been adjusted
- ⬜ The displayed levels of the Sel Mahum Camp and Giant's Cave hunting zones have been updated
- ⬜ Fixed an issue where monsters spawned in incorrect locations in certain hunting zones
- ⬜ Affected zones: Dragon Valley, Fire Dragon Swamp, Alligator Island, Dark Fortress, Werewolf Camp
- ⬜ Fixed an issue where Primeval Isle was displayed on the world map

## System Changes

### System Menu [Essence, Eva]

- ⬜ The system menu interface has been changed
- ⬜ The [?] button in the Help menu is now called Help
- ⬜ The Settings, which was previously displayed twice, now appears only once in the bottom menu
- ⬜ A dedicated Crafting button added
- ⬜ The button order in the system menu has been changed

| System Menu Layout | System Menu Layout | System Menu Layout | System Menu Layout | System Menu Layout |
|---|---|---|---|---|
| World Trade | Aden Laboratory | 4game | Patterns | Special Crafting |
| Dolls | Gift Calendar | Elemental Spirits | Macros | Collections |
| Quests | Teleport | Quests | Revenge | Actions |
| Special Hunting Zones | Inventory | Map | Skills | Ranking |
| Mailbox | | Character Status | | Jewelry |

### System Menu [Samurai]

| System Menu Layout |  |  |  |  |
|---|---|---|---|---|
| World Trade | Aden Laboratory | 4game | Collections | Special Crafting |
| Dolls | Gift Calendar | Elemental Spirits | Macros | |
| Quests | Teleport | Quests | Revenge | Actions |
| Special Hunting Zones | Inventory | Map | Skills | Ranking |
| Mailbox | | Character Status | | Jewelry |

### Damage Text

- ⬜ The visibility of damage text from attack skills has been improved

### Other Interface Changes

- ⬜ Unnecessary buttons have been removed from the sidebar, new buttons have been added and their order has been changed for greater convenience

| Before | After |
|---|---|
| Sayha's Grace (removed) | Elemental Spirits |
| Elemental Spirits | Special Hunting Zones |
| Special Hunting Zones | Ranking |
| Ranking | Special Crafting (added) |

### Contacts

- ⬜ The Contacts interface has been changed
- ⬜ The tab order has been changed

| Before | After |
|---|---|
| Friends to Block to Tracking | Tracking to Friends to Block |

- ⬜ The Mail/Message/Chat buttons at the bottom of the Contacts window have been removed, and Message/Mail tabs have been added to the friends list
- ⬜ Double-click a character's name in the friends list to send a private message

### Clan Donations

- ⬜ The maximum number of daily clan donations has been changed: 3 to 5
- ⬜ Due to this change, the amount of Clan EXP granted for Advanced and Exceptional Donations has also been updated

| Category | Before | After |
|---|---|---|
| Advanced Donation | Clan EXP 100 | Clan EXP 60 |
| Exceptional Donation | Clan EXP 500 | Clan EXP 300 |

### Collections [Special]

- ⬜ New Collections have been added
- ⬜ Master Collection Marks can be used as substitute items in all Collections

| Name | Collection item; IIIIIIIVVVI | Collection Effect |
|---|---|---|
| Enhanced Weapon Set I; Special | +12 Damascus Sword; +12; +7 Lance; +7; +5 Battle Art Axe; +5; +5 Staff of Evil Spirits; +5; Demon's Dagger; | P. Atk. +80 |
| Enhanced Weapon Set II; Special | +12 Bellion Cestus; +12; +7 Guardian's Sword; +7; +7 Wizard's Tear; +7; +7 Kaim Vanul's Bones; +7; -; | M. Atk. +60 |
| Now It's a Luxury; Special | +6 Majestic Earring; +6; +6 Phoenix Ring; +6; +6 Majestic Necklace; +6; +6 Phoenix Necklace; +6; +6 Black Ore Necklace; +6; | Skill MP Consumption -2% |
| Supporting Accessories II; Special | +7 Talisman of Aden; +7; Agathion Bracelet Lv. 4; Talisman Bracelet Lv. 4; -; -; | Max HP +100 |
| Collector of Low-grade Purge Equipment I; Special | +4 Guardian Messenger's Spear; +4; +4 Torfe's Claw; +4; +4 Ancient Rapier; +4; +4 Giants' Club; +4; -; | M. Def. +150 |
| Collector of Low-grade Purge Equipment II; Special | +4 Butcher's Long Sword; +4; +4 Sel Mahum Sniper; +4; +4 Sealed Angel's Hammer; +4; +4 Deadman's Dagger; +4; +4 Excuro's Staff; +4; | P. Def. +120 |
| Collector of Low-grade Purge Equipment III; Special | +4 Turek Orc Overlord's Dual Swords; +4; +4 Berserker's Sword; +4; +4 Dragon Bone Blade; +4; +4 Lizard Slayer; +4; +4 Lizardman Shaman's Staff; +4; | Received Skill Critical Damage -2% |
| Courage of New Clan Members; Special | +3 Clan Cloak; +3; +3 Clan Circlet; +3; -; -; -; | P. Def. +80 |
| Courage of Experienced Clan Members; Special | +5 Clan Cloak; +5; +5 Clan Circlet; +5; -; -; -; | Received M. Skill Critical Damage -1% |
| Courage of Clan Veterans; Special | +7 Clan Cloak; +7; +7 Clan Circlet; +7; -; -; -; | Received Skill Critical Damage -1% |
| Blood Oath; Special | +8 Clan Cloak; +8; +8 Clan Circlet; +8; -; -; -; | Received damage -3% |
| Fashion Fanatic I; Special | +5 Dark Crystal Gloves (Heavy); +5; +4 Tallum Plate Armor; +4; +4 Avadon Boots (Robe); +4; Doom Shield; -; | P. Def. +31 |
| Fashion Fanatic II; Special | +4 Tallum Boots (Heavy); +4; +4 Tallum Gloves (Heavy); +4; Blue Wolf Helmet (Light); Blue Wolf Breastplate; Blue Wolf Gaiters; | P. Def. +27 |
| Fashion Fanatic III; Special | +4 Tallum Plate Armor; +4; +4 Blue Wolf Helmet (Heavy); +4; +4 Avadon Gloves (Heavy); +4; +4 Avadon Boots (Heavy); +4; -; | M. Def. +27 |
| Fashion Fanatic IV; Special | +4 Dark Crystal Helmet (Heavy); +4; Doom Plate Armor; Blue Wolf Gloves (Heavy); Doom Boots (Robe); Nassen's Earring; | Atk. Spd. +14 |
| Fashion Fanatic V; Special | +5 Dark Crystal Gloves (Light); +5; +4 Avadon Leather Armor; +4; +4 Doom Boots (Heavy); +4; +4 Mithril Helmet; +4; -; | M. Def. +29 |
| Fashion Fanatic VI; Special | +4 Avadon Boots (Robe); +4; +4 Doom Leather Armor; +4; +4 Blue Wolf Gloves (Light); +4; -; -; | Acquired XP/ SP +1% |
| +5 Doom Collection; Special | +5 Doom Helmet (Robe); +5; +5 Doom Helmet (Light); +5; +5 Doom Helmet (Heavy); +5; +5 Doom Boots (Heavy); +5; +5 Doom Gloves (Light); +5; +5 Doom Boots (Light); +5 | Max CP +65 |
| B-grade Weapon Set III; Special | Samurai Long Sword*Samurai Long Sword; Guardian's Sword; Staff of Evil Spirits; Star Buster; Bellion Cestus; | Max CP +80 |
| B-grade Weapon Set IV; Special | Demon's Dagger; Kaim Vanul's Bones; Colichemarde; Lance; Battle Art Axe; | Max MP +80 |
| B-grade Weapon Set V; Special | Damascus Sword; Wizard's Tear; Bow of Peril; Deadman's Glory; Dismantler; | Max HP +80 |
| Rapier and Gauntlets of Nightmare; Special | +5 White Lightning; +5; +5 Gauntlets of Nightmare (Heavy); +5; +5 Gauntlets of Nightmare (Light); +5; +5 Gauntlets of Nightmare (Robe); +5; -; | Received P. Skill Critical Rate -1% |
| Spear and Majestic Gauntlets; Special | +5 Halberd; +5; +5 Majestic Gauntlets - Heavy Armor; +5; +5 Majestic Gauntlets - Light Armor; +5; +5 Majestic Gauntlets - Robe; +5; -; | Received M. Skill Critical Damage -1% |
| Lv. 5 Jewel Set I; Special | Aquamarine Lv. 5; Amber Lv. 5; -; -; -; | Skill Power +1%, Max MP +50 |
| Lv. 5 Jewel Set II; Special | Emerald Lv. 5; Opal Lv. 5; -; -; -; | Received damage -1%, Max HP +50 |
| Lv. 5 Jewel Set III; Special | Sapphire Lv. 5; Emerald Lv. 5; Aquamarine Lv. 5; -; -; | P./ M. Def. +50, HP Recovery Potions' Effect +50 |
| +5 Pistols and Cannons; Special | +5 Zephyrus; +5; +5 Scofield; +5; +5 Volcano; +5; +5 Flint Pistols; +5; +5 Brass Pistols; +5; | Knockback/ Knockdown Resistance +1% |
| High-grade A-grade Weapon Set II; Special | +5 Barakiel's Axe; +5; +5 Sirra's Blade; +5; +5 Naga's Storm; +5; +5 Themis' Tongue; +5; -; | Suppression Resistance +1% |
| High-grade A-grade Weapon Set III; Special | +5 Cabrio's Hand; +5; +5 Zephyrus; +5; +5 Shyeed's Bow; +5; +5 Daimon Crystal; +5; -; | Imprisonment Resistance +1% |
| Sturdy Shields; Special | +5 Shield of Nightmare; +5; +5 Dark Crystal Shield; +5; +5 Doom Shield; +5; +5 Avadon Shield; +5; +5 Zubei's Shield; +5; +5 Tower Shield; +5 | Suppression Resistance +1% |
| Tatters; Special | +5 Sword of Miracles; +5; +5 Karmian Tunic; +5; +5 Karmian Stockings; +5; +5 Karmian Gloves; +5; +5 Karmian Boots; +5; | Pull Resistance +1% |
| Double Strike; Special | +5 Durendal; +5; +5 Eclair Bijou; +5; +5 Zubei's Stockings; +5; +5 Zubei's Tunic; +5; Doom Gloves (Heavy); Doom Gloves (Robe) | Hold Resistance +1% |
| Tallum Collection II; Special | +5 Tallum Blade*Damascus Sword; +5; Tallum Helmet (Light); Tallum Helmet (Robe); Tallum Helmet (Heavy); -; | Knockback/ Knockdown Resistance +1% |
| Doom vs Zubei; Special | +5 Doom Leather Armor; +5; +5 Doom Gloves (Light); +5; +5 Zubei's Gaiters; +5; +5 Zubei's Leather Shirt; +5; +5 Zubei's Leather Gaiters; +5; | Max MP +50 |
| Heavenly Splendor; Special | +5 Barakiel's Axe; +5; +5 Elysian; +5; +5 Majestic Circlet (Heavy); +5; +5 Majestic Boots (Heavy); +5; +5 Majestic Gauntlets - Heavy Armor; +5; | Imprisonment Resistance +1% |
| One-handed Swords; Special | +6 Dark Legion's Edge; +6; +7 Keshanberk; +7; +7 Ultimate Sword; +7; +7 Tsurugi; +7; +7 Artisan's Sword; +7; +7 Saber; +7 | Suppression Resistance +1% |
| Daggers; Special | +6 Naga's Storm; +6; +7 Demon's Dagger; +7; +7 Grace Dagger; +7; +7 Crystal Dagger; +7; +7 Mystic Knife; +7; +7 Shillien Knife; +7 | Pull Resistance +1% |
| Collector of Mid-grade Purge Equipment I; Special | +9 Guardian Messenger's Spear; +9; +9 Torfe's Claw; +9; +9 Ancient Rapier; +9; +9 Giants' Club; +9; -; | M. Def. +23 |
| Collector of Mid-grade Purge Equipment II; Special | +9 Butcher's Long Sword; +9; +9 Sel Mahum Sniper; +9; +9 Sealed Angel's Hammer; +9; +9 Deadman's Dagger; +9; +9 Excuro's Staff; +9; | HP Recovery Potions' Effect +5 |
| Collector of Mid-grade Purge Equipment III; Special | +9 Turek Orc Overlord's Dual Swords; +9; +9 Berserker's Sword; +9; +9 Dragon Bone Blade; +9; +9 Lizard Slayer; +9; +9 Lizardman Shaman's Staff; +9; | HP Recovery Potions' Effect +5 |
| Collector of High-grade Purge Equipment I; Special | +12 Guardian Messenger's Spear; +12; +12 Torfe's Claw; +12; +12 Ancient Rapier; +12; +12 Giants' Club; +12; -; | Received P. Skill Critical Damage -1% |
| Collector of High-grade Purge Equipment II; Special | +12 Butcher's Long Sword; +12; +12 Sel Mahum Sniper; +12; +12 Sealed Angel's Hammer; +12; +12 Deadman's Dagger; +12; +12 Excuro's Staff; +12; | Received M. Skill Critical Rate -1% |
| Collector of High-grade Purge Equipment III; Special | +12 Turek Orc Overlord's Dual Swords; +12; +12 Berserker's Sword; +12; +12 Dragon Bone Blade; +12; +12 Lizard Slayer; +12; +12 Lizardman Shaman's Staff; +12; | Received M. Skill Critical Rate -1% |
| Enhanced Weapons - Cruma Tower; Special | +12 Excuro's Staff; +12; +12 Torfe's Claw; +12; -; -; -; | Received M. Skill Critical Damage -1% |
| Enhanced Weapons - Silent Valley; Special | +12 Giants' Club; +12; +12 Ancient Rapier; +12; -; -; -; | Received P. Skill Critical Damage -1% |
| Enhanced Weapons - Plains of the Lizardmen; Special | +12 Lizardman Shaman's Staff; +12; +12 Lizard Slayer; +12; -; -; -; | Received P. Skill Critical Rate -1% |
| Enhanced Weapons - Tower of Insolence; Special | +12 Guardian Messenger's Spear; +12; +12 Sealed Angel's Hammer; +12; -; -; -; | Received P. Skill Critical Rate -1% |
| Enhanced Weapons - Dragon Valley; Special | +12 Deadman's Dagger; +12; +12 Dragon Bone Blade; +12; -; -; -; | Received M. Skill Critical Damage -1% |
| At the Origins; Special | +9 Lizardman Shaman's Staff; +9; +9 Lizard Slayer; +9; +9 Giants' Club; +9; +9 Ancient Rapier; +9; -; | P. Def. +23 |
| +4 Eva's Keeper; Special | +4 Cloak of Protection; +4; +4 Talisman of Eva; +4; +4 Dragon Belt; +4; -; -; | P./ M. Def. +40 |
| No Duals from Three Swords; Special | +5 Keshanberk*Damascus; +5; +5 Keshanberk*Keshanberk; +5; +9 Soldat Estoc; +9; +9 Blinzlasher; +9; +9 Chevalier Rapier; +9; | Hold Resistance +0.5% |
| Swift and Thin Weapon II; Special | +5 Eclair Bijou; +5; +5 White Lightning; +5; +9 Chevalier Rapier; +9; +9 Admiral's Estoc; +9; -; | Hold Resistance +0.5% |
| Dark Heavy Armor; Special | +6 Dark Crystal Breastplate; +6; +4 Dark Crystal Gaiters; +4; +6 Dark Crystal Gloves (Heavy); +6; +6 Dark Crystal Boots (Heavy); +6; +6 Dark Crystal Helmet (Heavy); +6; | Received P. Skill Critical Damage -0.5% |
| Dark Light Armor; Special | +6 Dark Crystal Leather Armor; +6; +4 Dark Crystal Leggings; +4; +6 Dark Crystal Gloves (Light); +6; +6 Dark Crystal Boots (Light); +6; +6 Dark Crystal Helmet (Light); +6; | Received P. Skill Critical Damage -0.5% |
| Dark Robe; Special | +6 Dark Crystal Robe; +6; +6 Dark Crystal Gloves (Robe); +6; +6 Dark Crystal Boots (Robe); +6; +6 Dark Crystal Helmet (Robe); +6; -; | Received P. Skill Critical Damage -0.5% |
| Majestic Heavy Armor; Special | +6 Majestic Plate Armor; +6; +5 Majestic Gauntlets - Heavy Armor; +5; +5 Majestic Boots (Heavy); +5; +5 Majestic Circlet (Heavy); +5; -; | Received P. Skill Critical Rate -0.5% |
| Majestic Light Armor; Special | +6 Majestic Leather Armor; +6; +5 Majestic Gauntlets - Light Armor; +5; +5 Majestic Boots (Light); +5; +5 Majestic Circlet (Light); +5; -; | Received P. Skill Critical Rate -0.5% |
| Majestic Robe; Special | +6 Majestic Robe; +6; +5 Majestic Gauntlets - Robe; +5; +5 Majestic Boots (Robe); +5; +5 Majestic Circlet (Robe); +5; -; | Received P. Skill Critical Rate -0.5% |
| Heavy Armor of Nightmare; Special | +6 Armor of Nightmare; +6; +5 Gauntlets of Nightmare (Heavy); +5; +5 Boots of Nightmare (Heavy); +5; +5 Helm of Nightmare (Heavy); +5; -; | Received M. Skill Critical Rate -0.5% |
| Light Armor of Nightmare; Special | +6 Leather Armor of Nightmare; +6; +5 Gauntlets of Nightmare (Light); +5; +5 Boots of Nightmare (Light); +5; +5 Helm of Nightmare (Light); +5; -; | Received M. Skill Critical Rate -0.5% |
| Robe of Nightmare; Special | +6 Robe of Nightmare; +6; +5 Gauntlets of Nightmare (Robe); +5; +5 Boots of Nightmare (Robe); +5; +5 Helm of Nightmare (Robe); +5; -; | Received M. Skill Critical Rate -0.5% |
| Tallum Heavy Armor; Special | +6 Tallum Plate Armor; +6; +6 Tallum Gloves (Heavy); +6; +6 Tallum Boots (Heavy); +6; +6 Tallum Helmet (Heavy); +6; -; | Received M. Skill Critical Damage -0.5% |
| Tallum Light Armor; Special | +6 Tallum Leather Armor; +6; +6 Tallum Gloves (Light); +6; +6 Tallum Boots (Light); +6; +6 Tallum Helmet (Light); +6; -; | Received M. Skill Critical Damage -0.5% |
| Tallum Robe; Special | +6 Tallum Tunic; +6; +4 Tallum Stockings; +4; +6 Tallum Boots (Robe); +6; +6 Tallum Helmet (Robe); +6; +6 Tallum Gloves (Robe); +6; | Received M. Skill Critical Damage -0.5% |
| Polite Address; Special | +6 Infernal Master; +6; +5 Dragon Slayer; +5; +5 Branch of the Mother Tree; +5; +5 Doom Crusher; +5; -; | Max HP/ MP/ CP +130 |
| Long Knives; Special | +6 Tiphon's Spear; +6; +5 Tallum Glaive; +5; +9 Great Axe; +9; +9 Lance; +9; -; | Skill MP Consumption -1% |
| Best Left-hand Equipment; Special | +6 Sigil of Inevitability; +6; +6 Shield of Vengeance; +6; -; -; -; | P./ M. Def. +100 |
| Full Fire Set; Special | +5 Flaming Tunic; +5; +5 Flaming Stockings; +5; +5 Helmet of Mana; +5; +5 Stun Gauntlets; +5; +5 Boots of Evasion; +5; | Hold Resistance +0.5% |
| Full Ice Set; Special | +5 Ice Crystal Breastplate; +5; +5 Ice Crystal Gaiters; +5; +5 Helmet of Mana; +5; +5 Stun Gauntlets; +5; +5 Boots of Evasion; +5; | Suppression Resistance +0.5% |
| Full Lightning Set; Special | +5 Leather Armor of Lightning; +5; +5 Leather Leggings of Lightning; +5; +5 Helmet of Mana; +5; +5 Stun Gauntlets; +5; +5 Boots of Evasion; +5; | Suppression Resistance +0.5% |
| Look in Your Warehouse; Special | +5 Blue Wolf Leather Armor; +5; +5 Stick of Eternity; +5; +5 Nassen's Earring; +5; -; -; | M. Def. +5 |
| +9 Battle Axes; Special | +5 Pata; +5; +9 Battle Axe; +9; +5 Skull Graver; +5; +5 Noble Elven Bow; +5; +5 Dark Screamer; +5; | Max HP +30 |
| Accessories of Insolence, Dragon Valley and Protection; Special | +5 Dragon Valley's Earring; +5; +5 Ring of Insolence; +5; +5 Earring of Protection; +5; +5 Ring of Protection; +5; +5 Necklace of Protection; +5; | Received P. Skill Critical Rate -0.5% |
| Battle in the Tower of Insolence; Special | +7 Guardian Messenger's Spear; +7; +7 Sealed Angel's Hammer; +7; +7 Ring of Insolence; +7; -; -; | Received P. Skill Critical Damage -0.5% |
| Boss' Rare Ring; Special | Baium's Ring; Queen Ant's Ring; Core's Ring; -; -; | Suppression Resistance +2%, Dagger Resistance +1% |
| Boss' Rare Earring; Special | Antharas' Earring; Zaken's Earring; Orfen's Earring; -; -; | Suppression Resistance +2%, Dagger Resistance +1.5% |
| Giant's Cave's Enchanted Weapons; Special | +12 Giant's One-handed Axe; +12; +12 Giant's Two-handed Staff; +12; -; -; -; | Received Skill Critical Damage -0.5% |
| Goddard Territory's Enchanted Weapons; Special | +12 Spear of Xilenos; +12; +6 Shield of Xilenos; +6; -; -; -; | Received Skill Critical Damage -0.5% |
| Dragons and Giants; Special | +9 Deadman's Dagger; +9; +9 Dragon Bone Blade; +9; +9 Excuro's Staff; +9; +9 Torfe's Claw; +9; -; | Hold Resistance +0.5% |
| Threat to Gludin; Special | +9 Berserker's Sword; +9; +9 Sel Mahum Sniper; +9; +9 Turek Orc Overlord's Dual Swords; +9; +9 Butcher's Long Sword; +9; -; | Hold Resistance +0.5% |
| Giants vs. Xilenos; Special | +9 Giant's One-handed Axe; +9; +9 Giant's Two-handed Staff; +9; +12 Spear of Xilenos; +12; +5 Shield of Xilenos; +5; -; | Received AoE Skill Damage -1% |
| Head Accessory; Special | +5 Circlet of Hero; +5; +5 Phantom Mask; +5; +5 Piercing mask; +5; -; -; | Skill MP Consumption -1% |
| Masquerade I; Special | +6 Phantom Mask; +6; +6 Piercing mask; +6; -; -; -; | P./ M. Atk. +100 |
| Masquerade II; Special | +7 Phantom Mask; +7; +7 Piercing mask; +7; -; -; -; | P./ M. Def. +300 |
| Venir's Research I; Special | Venir's Talisman Lv. 12; Venir's Talisman Lv. 8; Venir's Talisman Lv. 5; -; -; | Received Skill Critical Rate -1%, received Skill Critical Damage -1% |

- ⬜ Master Collection Marks no longer drop from monsters in the hunting zones below

| Hunting Zones |
|---|
| Dragon Valley |
| Bee Hive |
| Cruma Tower |
| Alligator Island |
| Melat Lizardmen Lands |
| Hot Springs |
| Gord Canyon |
| Seal of Shillien |
| Giant's Cave Entrance |
| Orc Camp (Turek Barracks) |
| Atzakan Temple |
| Forgotten Garden |
| Tower of Insolence, Floors 1-3 |
| Hellbound (Beleth's Magic Megaliths) |
| Hellbound (Satina's Laboratory) |
| Hellbound (Otherworldly Tower) |

- ⬜ The effects of Sealed Collection Book event Collections have been changed as follows
- ⬜ Seasonal Collections are event Collections that reset on the 1st day of every month at 06:30. They will be added to the game on August 1, 2026
- ⬜ The Sealed Collection Book can be enchanted using a Scroll: Enchant Ornaments [Sealed]

| Category | Collection Name | Previous Effect | New Effect |
|---|---|---|---|
| Events and Promotions | +8 Sealed Collection Book | EXP and SP Bonus +5%, HP/MP Recovery Bonus +2 | PvE Damage Bonus +5%, PvE Damage Bonus +1%, HP/MP Recovery Bonus +2 |
| Events and Promotions | +9 Sealed Collection Book | PvE Damage Bonus +5%, PvE Damage Bonus +3% | PvE Damage Bonus +5%, PvE Damage Bonus +3%, P. Atk./M. Atk. +100 |
| Events and Promotions | Unsealed Collection Book | EXP and SP Bonus +5%, Received PvP Damage -3%, P. Def./M. Def. +300, P. Atk./M. Atk. +300 | EXP and SP Bonus +10%, Received PvP Damage -3%, P. Def./M. Def. +400, P. Atk./M. Atk. +300 |

### World Trade

- ⬜ A Guardians section has been added to World Trade
- ⬜ The following can now be listed in World Trade: items that summon an unsealed Guardian
- ⬜ When a Guardian is listed in World Trade, its level, name, mastery and skills are retained
- ⬜ The conditions for listing Guardian Necklaces and Contracts in World Trade have been changed as follows:
- ⬜ Only Lv. 40 and above Guardians can be listed
- ⬜ A Guardian cannot be listed while equipment is equipped or while the Guardian is summoned

### Appearance Display

- ⬜ Armor appearances for the Warg, Samurai and Element Weaver classes have been changed. They are now added and applied through the Jewelry menu
- ⬜ Class information has been added to cosmetic armor appearances

| Class | Appearance | Appearance | Appearance | Appearance | Appearance |
|---|---|---|---|---|---|
|  | Hanbok | Swimsuit | Formal Wear | School Uniform | Metal Suit |
| Warg | + | + | + | + | + |
| Samurai | + | + | + | + | + |
| Element Weaver | + | + | | | |

- ⬜ The restriction information for classes that can add armor appearance items has been adjusted

### Missions

- ⬜ New missions have been added
- ⬜ A mission has been added that can be completed by speaking with the Hermit or Feldmar, who appear after the Antharas raid
- ⬜ A mission has been added that can be completed by speaking with Herpha, who appears after the Valakas raid

| Name | Target | Features | Reward |
|---|---|---|---|
| Defeat the Legion of Darkness' Boss | Daily mission per account. A reward is given for defeating the Legion of Darkness' boss. | Type: Daily Mission; The mission can be completed by only one character of the account.; Level:85+ | Red Lantern (Time-limited)x5 Cross-server War Pointsx30 |
| Battle with Dark Sovereign | Weekly mission. A reward is given for talking to Erdo after defeating Kain van Halter during the "Battle with Dark Sovereign" mission. You must be in a party or a command channel. | Type: Weekly Mission; The mission can be completed by only one character of the account.; Level:85+; Available: from July 29, 2026 (10:00 AM) until September 2, 2026 (10:00 AM) | Red Lantern (Time-limited)x50 Spirit Orex900 Berserker's Scrollx5 Enriax2 Growth Support Box (Time-limited)x5 Clan XPx1750 Mission Pointsx15 |
| Defeat the Dark Stronghold's Boss | Daily mission per account. A reward is given for interacting with Anger Seal Stone received after killing the Dark Stronghold's boss. | Type: Daily Mission; The mission can be completed by only one character of the account.; Level:85+ | Red Lantern (Time-limited)x10 Cross-server War Pointsx30 |
| Dark Stronghold's Supplies Sabotage | Daily mission per account. A reward is given for defeating 50 Fortress Suppliers in the Dark Stronghold. | Type: Daily Mission; The mission can be completed by only one character of the account.; Level:85+; Available: from July 29, 2026 (10:00 AM) until September 2, 2026 (10:00 AM) | Red Lantern (Time-limited)x5 Dark Stronghold's Time Stone (Time-limited)x1 Growth Support Box (Time-limited)x1 Cross-server War Pointsx20 |
| 1st Server in the Cross-server War Rankings | Weekly mission. A reward is given for taking the 1st place among the servers in the Cross-server war rankings. | Type: Weekly Mission; The mission can be completed by only one character of the account.; Level:85+ | Dark Stronghold's Summon Coupon: Doll (Common - Heroic) - 11-timex1 Scroll: Boost Defensex3 Spirit Orex200 |
| 2nd ~ 4th Server in the Cross-server War Rankings | Weekly mission. A reward is given for taking the 2nd to 4th place among the servers in the Cross-server war rankings. | Type: Weekly Mission; The mission can be completed by only one character of the account.; Level:85+ | Scroll: Boost Attackx3 Spirit Orex50 |
| Hunt in the Forgotten Garden | A reward is given for killing titled monsters in the Forgotten Garden. To learn more, check the 'World zone' section of the Special Zones UI. | Type: Weekly Mission; The mission can be completed by only one character of the account.; Level:76+ | Essence Enchant Kit: Talisman of Speedx20 Enchant Kit: Talisman of Evax20 Enchant Kit: Talisman of Authorityx20 Ancient Adenax200Eva, Samurai Enchant Kit: Talisman of Speedx20 Enchant Kit: Talisman of Evax20 Enchant Kit: Talisman of Authorityx20 Spirit Orex1000 |
| Battle with Andreas van Halter | Weekly mission. A reward is given for talking to Supreme Seer after defeating Andreas van Halter during the Pagan Temple raid. You must be in a party or a command channel. | Type: Weekly Mission; The mission can be completed by only one character of the account.; Level:90+ | Red Lantern (Time-limited)x100 Berserker's Scrollx5 Enriax2 Clan XPx1750 Mission Pointsx15 |
| Battle with Earth Dragon Antharas | Weekly mission per account. A reward is given for talking with Herphah after the battle with Antharas in Antharas' Nest. The dungeon becomes available at 22:00 (Sunday) through the corresponding UI. | Type: Weekly Mission; The mission can be completed by only one character of the account.; Level:88+; Available: from July 29, 2026 (10:00 AM) until September 2, 2026 (10:00 AM) | Red Lantern (Time-limited)x350 Growth Support Box (Time-limited)x5 |
| Battle with Fire Dragon Valakas | Weekly mission per account. A reward is given for talking with Hermit or Feldmar after the battle with Valakas in Valakas' Nest. The dungeon becomes available at 19:00 (Sunday) through the corresponding UI. | Type: Weekly Mission; The mission can be completed by only one character of the account.; Level:88+ | Essence, Eva Red Lantern (Time-limited)x350 |

- ⬜ Completing the quests Exploring the Realm of Dreams and Orc Fortress Assault now grants temporary Beacons that disappear during weekly maintenance instead of permanent ones

### Changed Missions

- ⬜ Certain missions have been updated

| Name | Target | Features | Reward |
|---|---|---|---|
| Incessant Training | A reward is given for killing Swordsman of Ordeal Minore in the Training Zone. To learn more, check the General section of the Special Zones UI. | Type: Daily Mission; The mission can be completed by only one character of the account.; Level:85+; Available: from July 29, 2026 (10:00 AM) until September 2, 2026 (10:00 AM) | Essence Ancient Adenax50 Red Lantern (Time-limited)x30 Asofex3 Growth Support Box (Time-limited)x1 Mission Pointsx20Eva, Samurai Spirit Orex500 Red Lantern (Time-limited)x30 Asofex3 Growth Support Box (Time-limited)x1 Clan XPx50 Mission Pointsx20 |

- ⬜ The missions Exploring Dragon Valley and Exploring the Frost Lord's Castle, which could be completed in the Ancient Ruins, have been removed
- ⬜ The missions Exploring the Primeval Garden, Exploring the Gardens of Eva and Hunting in the Lord's Garden, which were completed in the Forgotten Garden, have been removed
- ⬜ The completion level of the Incessant Training mission for the Training Dungeon is now the same as the dungeon entry level
- ⬜ The Transcendent Zone Chest containing a Soulshot Coupon has been removed from the daily quest reward list for Conquer the Transcendent Instance Zone

### Special Crafting

- ⬜ The items listed below have been removed from Special Crafting
- ⬜ Package: Wild Wind Helmet
- ⬜ Package: Red Flame Gauntlets
- ⬜ Package: Sea Boots
- ⬜ Refined Crystal (Time-limited)

### Celestial Armor Crafting

- ⬜ Six Celestial Armor Coupons have been added, depending on the materials used
- ⬜ Crafting costs differ by server
- ⬜ Essence

**Special**

| Product | Category | Limit | Result (item ID, chance, amount) | Crafting fee |
|---|---|---|---|---|
| Celestial Armor Coupon | Weapons/ / armor Armor | Unlimited; No time limit | Item 106490 10% x1; Item 106555 50% x1; Item 106585 40% x1 | +10 Helmet of Mana x1; Stun Gauntlets x1; Gloves of Silence x1; Boots of Evasion x1; Ice Crystal Breastplate x1; Ice Crystal Gaiters x1; Leather Armor of Lightning x1; Leather Leggings of Lightning x1; Flaming Tunic x1; Flaming Stockings x1; Transcendent Upgrade Stone x200; Transcendent Upgrade Stone Sealed x200; Adena x10 000 000 000; +10 Helmet of Protection x1; Gauntlets of Protection x1; Boots of Protection x1; Breastplate of Protection x1; Gaiters of Protection x1; Leather Armor of Protection x1; Leather Leggings of Protection x1; Tunic of Protection x1; Stockings of Protection x1; Transcendent Upgrade Stone x200; Transcendent Upgrade Stone Sealed x200; Adena x10 000 000 000; +10 Wild Wind Helmet x1; Red Flame Gauntlets x1; Sea Boots x1; Transcendent Upgrade Stone x200; Transcendent Upgrade Stone Sealed x200; Adena x10 000 000 000 |
| Celestial Armor Coupon | Weapons/ / armor Armor | Unlimited; No time limit | Item 106490 10% x1; Item 106556 50% x1; Item 106586 40% x1 | +10 Helmet of Mana Sealed x1; Stun Gauntlets Sealed x1; Gloves of Silence Sealed x1; Boots of Evasion Sealed x1; Ice Crystal Breastplate Sealed x1; Ice Crystal Gaiters Sealed x1; Leather Armor of Lightning Sealed x1; Leather Leggings of Lightning Sealed x1; Flaming Tunic Sealed x1; Flaming Stockings Sealed x1; Transcendent Upgrade Stone x300; Transcendent Upgrade Stone Sealed x300; Adena x20 000 000 000; +10 Helmet of Protection Sealed x1; Gauntlets of Protection Sealed x1; Boots of Protection Sealed x1; Breastplate of Protection Sealed x1; Gaiters of Protection Sealed x1; Leather Armor of Protection Sealed x1; Leather Leggings of Protection Sealed x1; Tunic of Protection Sealed x1; Stockings of Protection Sealed x1; Transcendent Upgrade Stone x300; Transcendent Upgrade Stone Sealed x300; Adena x20 000 000 000; +10 Wild Wind Helmet Sealed x1; Red Flame Gauntlets Sealed x1; Sea Boots Sealed x1; Transcendent Upgrade Stone x300; Transcendent Upgrade Stone Sealed x300; Adena x20 000 000 000 |
| Celestial Armor Coupon | Weapons/ / armor Armor | Unlimited; No time limit | Item 106490 15% x1; Item 106557 85% x1 | +10 Helmet of Mana x1; Stun Gauntlets x1; Gloves of Silence x1; Boots of Evasion x1; Ice Crystal Breastplate x1; Ice Crystal Gaiters x1; Leather Armor of Lightning x1; Leather Leggings of Lightning x1; Flaming Tunic x1; Flaming Stockings x1; Transcendent Upgrade Stone x200; Transcendent Upgrade Stone Sealed x200; Adena x10 000 000 000; +10 Helmet of Protection x1; Gauntlets of Protection x1; Boots of Protection x1; Breastplate of Protection x1; Gaiters of Protection x1; Leather Armor of Protection x1; Leather Leggings of Protection x1; Tunic of Protection x1; Stockings of Protection x1; Transcendent Upgrade Stone x200; Transcendent Upgrade Stone Sealed x200; Adena x10 000 000 000; +10 Wild Wind Helmet x1; Red Flame Gauntlets x1; Sea Boots x1; Transcendent Upgrade Stone x200; Transcendent Upgrade Stone Sealed x200; Adena x10 000 000 000 |
| Celestial Armor Coupon | Weapons/ / armor Armor | Unlimited; No time limit | Item 106490 15% x1; Item 106558 85% x1 | +10 Helmet of Mana Sealed x1; Stun Gauntlets Sealed x1; Gloves of Silence Sealed x1; Boots of Evasion Sealed x1; Ice Crystal Breastplate Sealed x1; Ice Crystal Gaiters Sealed x1; Leather Armor of Lightning Sealed x1; Leather Leggings of Lightning Sealed x1; Flaming Tunic Sealed x1; Flaming Stockings Sealed x1; Transcendent Upgrade Stone x300; Transcendent Upgrade Stone Sealed x300; Adena x20 000 000 000; +10 Helmet of Protection Sealed x1; Gauntlets of Protection Sealed x1; Boots of Protection Sealed x1; Breastplate of Protection Sealed x1; Gaiters of Protection Sealed x1; Leather Armor of Protection Sealed x1; Leather Leggings of Protection Sealed x1; Tunic of Protection Sealed x1; Stockings of Protection Sealed x1; Transcendent Upgrade Stone x300; Transcendent Upgrade Stone Sealed x300; Adena x20 000 000 000; +10 Wild Wind Helmet Sealed x1; Red Flame Gauntlets Sealed x1; Sea Boots Sealed x1; Transcendent Upgrade Stone x300; Transcendent Upgrade Stone Sealed x300; Adena x20 000 000 000 |
| Celestial Armor Coupon | Weapons/ / armor Armor | Unlimited; No time limit | Item 106490 30% x1; Item 106559 70% x1 | +10 Helmet of Mana x1; Stun Gauntlets x1; Gloves of Silence x1; Boots of Evasion x1; Ice Crystal Breastplate x1; Ice Crystal Gaiters x1; Leather Armor of Lightning x1; Leather Leggings of Lightning x1; Flaming Tunic x1; Flaming Stockings x1; Transcendent Upgrade Stone x200; Transcendent Upgrade Stone Sealed x200; Adena x10 000 000 000; +10 Helmet of Protection x1; Gauntlets of Protection x1; Boots of Protection x1; Breastplate of Protection x1; Gaiters of Protection x1; Leather Armor of Protection x1; Leather Leggings of Protection x1; Tunic of Protection x1; Stockings of Protection x1; Transcendent Upgrade Stone x200; Transcendent Upgrade Stone Sealed x200; Adena x10 000 000 000; +10 Wild Wind Helmet x1; Red Flame Gauntlets x1; Sea Boots x1; Transcendent Upgrade Stone x200; Transcendent Upgrade Stone Sealed x200; Adena x10 000 000 000 |
| Celestial Armor Coupon | Weapons/ / armor Armor | Unlimited; No time limit | Item 106490 30% x1; Item 106560 70% x1 | +10 Helmet of Mana Sealed x1; Stun Gauntlets Sealed x1; Gloves of Silence Sealed x1; Boots of Evasion Sealed x1; Ice Crystal Breastplate Sealed x1; Ice Crystal Gaiters Sealed x1; Leather Armor of Lightning Sealed x1; Leather Leggings of Lightning Sealed x1; Flaming Tunic Sealed x1; Flaming Stockings Sealed x1; Transcendent Upgrade Stone x300; Transcendent Upgrade Stone Sealed x300; Adena x20 000 000 000; +10 Helmet of Protection Sealed x1; Gauntlets of Protection Sealed x1; Boots of Protection Sealed x1; Breastplate of Protection Sealed x1; Gaiters of Protection Sealed x1; Leather Armor of Protection Sealed x1; Leather Leggings of Protection Sealed x1; Tunic of Protection Sealed x1; Stockings of Protection Sealed x1; Transcendent Upgrade Stone x300; Transcendent Upgrade Stone Sealed x300; Adena x20 000 000 000; +10 Wild Wind Helmet Sealed x1; Red Flame Gauntlets Sealed x1; Sea Boots Sealed x1; Transcendent Upgrade Stone x300; Transcendent Upgrade Stone Sealed x300; Adena x20 000 000 000 |
| Product | Category | Limit | Result (item ID, chance, amount) | Crafting fee |
|---|---|---|---|---|
| Celestial Armor Coupon |  | Unlimited; No time limit | Item 106490 10% x1; Item 106555 50% x1; Item 106585 40% x1 | +10 Helmet of Mana x1; Stun Gauntlets x1; Gloves of Silence x1; Boots of Evasion x1; Ice Crystal Breastplate x1; Ice Crystal Gaiters x1; Leather Armor of Lightning x1; Leather Leggings of Lightning x1; Flaming Tunic x1; Flaming Stockings x1; Transcendent Upgrade Stone x200; Transcendent Upgrade Stone Sealed x200; Adena x3 000 000 000; +10 Helmet of Protection x1; Gauntlets of Protection x1; Boots of Protection x1; Breastplate of Protection x1; Gaiters of Protection x1; Leather Armor of Protection x1; Leather Leggings of Protection x1; Tunic of Protection x1; Stockings of Protection x1; Transcendent Upgrade Stone x200; Transcendent Upgrade Stone Sealed x200; Adena x3 000 000 000; +10 Wild Wind Helmet x1; Red Flame Gauntlets x1; Sea Boots x1; Transcendent Upgrade Stone x200; Transcendent Upgrade Stone Sealed x200; Adena x3 000 000 000 |
| Celestial Armor Coupon |  | Unlimited; No time limit | Item 106490 10% x1; Item 106556 50% x1; Item 106586 40% x1 | +10 Helmet of Mana Sealed x1; Stun Gauntlets Sealed x1; Gloves of Silence Sealed x1; Boots of Evasion Sealed x1; Ice Crystal Breastplate Sealed x1; Ice Crystal Gaiters Sealed x1; Leather Armor of Lightning Sealed x1; Leather Leggings of Lightning Sealed x1; Flaming Tunic Sealed x1; Flaming Stockings Sealed x1; Transcendent Upgrade Stone x300; Transcendent Upgrade Stone Sealed x300; Adena x6 000 000 000; +10 Helmet of Protection Sealed x1; Gauntlets of Protection Sealed x1; Boots of Protection Sealed x1; Breastplate of Protection Sealed x1; Gaiters of Protection Sealed x1; Leather Armor of Protection Sealed x1; Leather Leggings of Protection Sealed x1; Tunic of Protection Sealed x1; Stockings of Protection Sealed x1; Transcendent Upgrade Stone x300; Transcendent Upgrade Stone Sealed x300; Adena x6 000 000 000; +10 Wild Wind Helmet Sealed x1; Red Flame Gauntlets Sealed x1; Sea Boots Sealed x1; Transcendent Upgrade Stone x300; Transcendent Upgrade Stone Sealed x300; Adena x6 000 000 000 |
| Celestial Armor Coupon |  | Unlimited; No time limit | Item 106490 15% x1; Item 106557 85% x1 | +10 Helmet of Mana x1; Stun Gauntlets x1; Gloves of Silence x1; Boots of Evasion x1; Ice Crystal Breastplate x1; Ice Crystal Gaiters x1; Leather Armor of Lightning x1; Leather Leggings of Lightning x1; Flaming Tunic x1; Flaming Stockings x1; Transcendent Upgrade Stone x200; Transcendent Upgrade Stone Sealed x200; Adena x3 000 000 000; +10 Helmet of Protection x1; Gauntlets of Protection x1; Boots of Protection x1; Breastplate of Protection x1; Gaiters of Protection x1; Leather Armor of Protection x1; Leather Leggings of Protection x1; Tunic of Protection x1; Stockings of Protection x1; Transcendent Upgrade Stone x200; Transcendent Upgrade Stone Sealed x200; Adena x3 000 000 000; +10 Wild Wind Helmet x1; Red Flame Gauntlets x1; Sea Boots x1; Transcendent Upgrade Stone x200; Transcendent Upgrade Stone Sealed x200; Adena x3 000 000 000 |
| Celestial Armor Coupon |  | Unlimited; No time limit | Item 106490 15% x1; Item 106558 85% x1 | +10 Helmet of Mana Sealed x1; Stun Gauntlets Sealed x1; Gloves of Silence Sealed x1; Boots of Evasion Sealed x1; Ice Crystal Breastplate Sealed x1; Ice Crystal Gaiters Sealed x1; Leather Armor of Lightning Sealed x1; Leather Leggings of Lightning Sealed x1; Flaming Tunic Sealed x1; Flaming Stockings Sealed x1; Transcendent Upgrade Stone x300; Transcendent Upgrade Stone Sealed x300; Adena x6 000 000 000; +10 Helmet of Protection Sealed x1; Gauntlets of Protection Sealed x1; Boots of Protection Sealed x1; Breastplate of Protection Sealed x1; Gaiters of Protection Sealed x1; Leather Armor of Protection Sealed x1; Leather Leggings of Protection Sealed x1; Tunic of Protection Sealed x1; Stockings of Protection Sealed x1; Transcendent Upgrade Stone x300; Transcendent Upgrade Stone Sealed x300; Adena x6 000 000 000; +10 Wild Wind Helmet Sealed x1; Red Flame Gauntlets Sealed x1; Sea Boots Sealed x1; Transcendent Upgrade Stone x300; Transcendent Upgrade Stone Sealed x300; Adena x6 000 000 000 |
| Celestial Armor Coupon |  | Unlimited; No time limit | Item 106490 30% x1; Item 106559 70% x1 | +10 Helmet of Mana x1; Stun Gauntlets x1; Gloves of Silence x1; Boots of Evasion x1; Ice Crystal Breastplate x1; Ice Crystal Gaiters x1; Leather Armor of Lightning x1; Leather Leggings of Lightning x1; Flaming Tunic x1; Flaming Stockings x1; Transcendent Upgrade Stone x200; Transcendent Upgrade Stone Sealed x200; Adena x3 000 000 000; +10 Helmet of Protection x1; Gauntlets of Protection x1; Boots of Protection x1; Breastplate of Protection x1; Gaiters of Protection x1; Leather Armor of Protection x1; Leather Leggings of Protection x1; Tunic of Protection x1; Stockings of Protection x1; Transcendent Upgrade Stone x200; Transcendent Upgrade Stone Sealed x200; Adena x3 000 000 000; +10 Wild Wind Helmet x1; Red Flame Gauntlets x1; Sea Boots x1; Transcendent Upgrade Stone x200; Transcendent Upgrade Stone Sealed x200; Adena x3 000 000 000 |
| Celestial Armor Coupon |  | Unlimited; No time limit | Item 106490 30% x1; Item 106560 70% x1 | +10 Helmet of Mana Sealed x1; Stun Gauntlets Sealed x1; Gloves of Silence Sealed x1; Boots of Evasion Sealed x1; Ice Crystal Breastplate Sealed x1; Ice Crystal Gaiters Sealed x1; Leather Armor of Lightning Sealed x1; Leather Leggings of Lightning Sealed x1; Flaming Tunic Sealed x1; Flaming Stockings Sealed x1; Transcendent Upgrade Stone x300; Transcendent Upgrade Stone Sealed x300; Adena x6 000 000 000; +10 Helmet of Protection Sealed x1; Gauntlets of Protection Sealed x1; Boots of Protection Sealed x1; Breastplate of Protection Sealed x1; Gaiters of Protection Sealed x1; Leather Armor of Protection Sealed x1; Leather Leggings of Protection Sealed x1; Tunic of Protection Sealed x1; Stockings of Protection Sealed x1; Transcendent Upgrade Stone x300; Transcendent Upgrade Stone Sealed x300; Adena x6 000 000 000; +10 Wild Wind Helmet Sealed x1; Red Flame Gauntlets Sealed x1; Sea Boots Sealed x1; Transcendent Upgrade Stone x300; Transcendent Upgrade Stone Sealed x300; Adena x6 000 000 000 |

### Dragon Weapon Crafting

- ⬜ 14 Dragon Weapon types can now be crafted using various items
- ⬜ Switch between the tabs to view the crafting options
- ⬜ Two-handed Sword
- ⬜ Dual Swords
- ⬜ Spear
- ⬜ Axe
- ⬜ Firearms
- ⬜ Rapier
- ⬜ Magic Blunt
- ⬜ Crafting costs differ by server
- ⬜ Essence

**Special**

| Product | Category | Limit | Result (item ID, chance, amount) | Crafting fee |
|---|---|---|---|---|
| Dragon Weapon - Two-handed Sword | Weapons/ / armor Dragon weapon type | Unlimited; No time limit | Item 103877 25% x1; Item 103835 25% x1; Item 103849 25% x1; Item 103863 25% x1 | Valakas' Two-handed Sword x1; Fafurion's Two-handed Sword x1; Antharas' Two-handed Sword x1; Lindvior's Two-handed Sword x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Two-handed Sword x1; Fafurion's Two-handed Sword x1; Antharas' Two-handed Sword x1; Lindvior's Two-handed Sword x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Two-handed Sword x1; Fafurion's Two-handed Sword x1; Antharas' Two-handed Sword x1; Lindvior's Two-handed Sword x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Two-handed Sword x1; Fafurion's Two-handed Sword x1; Antharas' Two-handed Sword x1; Lindvior's Two-handed Sword x1; Aden Essence x6; Adena x7 000 000 000 |
| +1 Dragon Weapon - Two-handed Sword | Weapons/ / armor Dragon weapon type | Unlimited; No time limit |  | Valakas' Two-handed Sword x1; Fafurion's Two-handed Sword x1; Antharas' Two-handed Sword x1; Lindvior's Two-handed Sword x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Two-handed Sword x1; Fafurion's Two-handed Sword x1; Antharas' Two-handed Sword x1; Lindvior's Two-handed Sword x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Two-handed Sword x1; Fafurion's Two-handed Sword x1; Antharas' Two-handed Sword x1; Lindvior's Two-handed Sword x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Two-handed Sword x1; Fafurion's Two-handed Sword x1; Antharas' Two-handed Sword x1; Lindvior's Two-handed Sword x1; Aden Essence x6; Adena x7 000 000 000 |
| +2 Dragon Weapon - Two-handed Sword | Weapons/ / armor Dragon weapon type | Unlimited; No time limit |  | Valakas' Two-handed Sword x1; Fafurion's Two-handed Sword x1; Antharas' Two-handed Sword x1; Lindvior's Two-handed Sword x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Two-handed Sword x1; Fafurion's Two-handed Sword x1; Antharas' Two-handed Sword x1; Lindvior's Two-handed Sword x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Two-handed Sword x1; Fafurion's Two-handed Sword x1; Antharas' Two-handed Sword x1; Lindvior's Two-handed Sword x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Two-handed Sword x1; Fafurion's Two-handed Sword x1; Antharas' Two-handed Sword x1; Lindvior's Two-handed Sword x1; Aden Essence x6; Adena x7 000 000 000 |
| +3 Dragon Weapon - Two-handed Sword | Weapons/ / armor Dragon weapon type | Unlimited; No time limit |  | Valakas' Two-handed Sword x1; Fafurion's Two-handed Sword x1; Antharas' Two-handed Sword x1; Lindvior's Two-handed Sword x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Two-handed Sword x1; Fafurion's Two-handed Sword x1; Antharas' Two-handed Sword x1; Lindvior's Two-handed Sword x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Two-handed Sword x1; Fafurion's Two-handed Sword x1; Antharas' Two-handed Sword x1; Lindvior's Two-handed Sword x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Two-handed Sword x1; Fafurion's Two-handed Sword x1; Antharas' Two-handed Sword x1; Lindvior's Two-handed Sword x1; Aden Essence x6; Adena x7 000 000 000 |
| Dragon Weapon - Two-handed Sword (Sealed) | Weapons/ / armor Dragon weapon type | Unlimited; No time limit | Item 105367 25% x1; Item 105328 25% x1; Item 105341 25% x1; Item 105354 25% x1 | Valakas' Two-handed Sword Sealed x1; Fafurion's Two-handed Sword Sealed x1; Antharas' Two-handed Sword Sealed x1; Lindvior's Two-handed Sword Sealed x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Two-handed Sword Sealed x1; Fafurion's Two-handed Sword Sealed x1; Antharas' Two-handed Sword Sealed x1; Lindvior's Two-handed Sword Sealed x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Two-handed Sword Sealed x1; Fafurion's Two-handed Sword Sealed x1; Antharas' Two-handed Sword Sealed x1; Lindvior's Two-handed Sword Sealed x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Two-handed Sword Sealed x1; Fafurion's Two-handed Sword Sealed x1; Antharas' Two-handed Sword Sealed x1; Lindvior's Two-handed Sword Sealed x1; Aden Essence x6; Adena x7 000 000 000 |
| +1 Dragon Weapon - Two-handed Sword (Sealed) | Weapons/ / armor Dragon weapon type | Unlimited; No time limit |  | Valakas' Two-handed Sword Sealed x1; Fafurion's Two-handed Sword Sealed x1; Antharas' Two-handed Sword Sealed x1; Lindvior's Two-handed Sword Sealed x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Two-handed Sword Sealed x1; Fafurion's Two-handed Sword Sealed x1; Antharas' Two-handed Sword Sealed x1; Lindvior's Two-handed Sword Sealed x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Two-handed Sword Sealed x1; Fafurion's Two-handed Sword Sealed x1; Antharas' Two-handed Sword Sealed x1; Lindvior's Two-handed Sword Sealed x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Two-handed Sword Sealed x1; Fafurion's Two-handed Sword Sealed x1; Antharas' Two-handed Sword Sealed x1; Lindvior's Two-handed Sword Sealed x1; Aden Essence x6; Adena x7 000 000 000 |
| +2 Dragon Weapon - Two-handed Sword (Sealed) | Weapons/ / armor Dragon weapon type | Unlimited; No time limit |  | Valakas' Two-handed Sword Sealed x1; Fafurion's Two-handed Sword Sealed x1; Antharas' Two-handed Sword Sealed x1; Lindvior's Two-handed Sword Sealed x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Two-handed Sword Sealed x1; Fafurion's Two-handed Sword Sealed x1; Antharas' Two-handed Sword Sealed x1; Lindvior's Two-handed Sword Sealed x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Two-handed Sword Sealed x1; Fafurion's Two-handed Sword Sealed x1; Antharas' Two-handed Sword Sealed x1; Lindvior's Two-handed Sword Sealed x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Two-handed Sword Sealed x1; Fafurion's Two-handed Sword Sealed x1; Antharas' Two-handed Sword Sealed x1; Lindvior's Two-handed Sword Sealed x1; Aden Essence x6; Adena x7 000 000 000 |
| +3 Dragon Weapon - Two-handed Sword (Sealed) | Weapons/ / armor Dragon weapon type | Unlimited; No time limit |  | Valakas' Two-handed Sword Sealed x1; Fafurion's Two-handed Sword Sealed x1; Antharas' Two-handed Sword Sealed x1; Lindvior's Two-handed Sword Sealed x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Two-handed Sword Sealed x1; Fafurion's Two-handed Sword Sealed x1; Antharas' Two-handed Sword Sealed x1; Lindvior's Two-handed Sword Sealed x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Two-handed Sword Sealed x1; Fafurion's Two-handed Sword Sealed x1; Antharas' Two-handed Sword Sealed x1; Lindvior's Two-handed Sword Sealed x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Two-handed Sword Sealed x1; Fafurion's Two-handed Sword Sealed x1; Antharas' Two-handed Sword Sealed x1; Lindvior's Two-handed Sword Sealed x1; Aden Essence x6; Adena x7 000 000 000 |
| Product | Category | Limit | Result (item ID, chance, amount) | Crafting fee |
|---|---|---|---|---|
| Dragon Weapon - Two-handed Sword |  | Unlimited; No time limit | Item 103877 25% x1; Item 103835 25% x1; Item 103849 25% x1; Item 103863 25% x1 | Valakas' Two-handed Sword x1; Fafurion's Two-handed Sword x1; Antharas' Two-handed Sword x1; Lindvior's Two-handed Sword x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Two-handed Sword x1; Fafurion's Two-handed Sword x1; Antharas' Two-handed Sword x1; Lindvior's Two-handed Sword x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Two-handed Sword x1; Fafurion's Two-handed Sword x1; Antharas' Two-handed Sword x1; Lindvior's Two-handed Sword x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Two-handed Sword x1; Fafurion's Two-handed Sword x1; Antharas' Two-handed Sword x1; Lindvior's Two-handed Sword x1; Aden Essence x6; Adena x1 000 000 000 |
| +1 Dragon Weapon - Two-handed Sword |  | Unlimited; No time limit |  | Valakas' Two-handed Sword x1; Fafurion's Two-handed Sword x1; Antharas' Two-handed Sword x1; Lindvior's Two-handed Sword x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Two-handed Sword x1; Fafurion's Two-handed Sword x1; Antharas' Two-handed Sword x1; Lindvior's Two-handed Sword x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Two-handed Sword x1; Fafurion's Two-handed Sword x1; Antharas' Two-handed Sword x1; Lindvior's Two-handed Sword x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Two-handed Sword x1; Fafurion's Two-handed Sword x1; Antharas' Two-handed Sword x1; Lindvior's Two-handed Sword x1; Aden Essence x6; Adena x1 000 000 000 |
| +2 Dragon Weapon - Two-handed Sword |  | Unlimited; No time limit |  | Valakas' Two-handed Sword x1; Fafurion's Two-handed Sword x1; Antharas' Two-handed Sword x1; Lindvior's Two-handed Sword x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Two-handed Sword x1; Fafurion's Two-handed Sword x1; Antharas' Two-handed Sword x1; Lindvior's Two-handed Sword x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Two-handed Sword x1; Fafurion's Two-handed Sword x1; Antharas' Two-handed Sword x1; Lindvior's Two-handed Sword x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Two-handed Sword x1; Fafurion's Two-handed Sword x1; Antharas' Two-handed Sword x1; Lindvior's Two-handed Sword x1; Aden Essence x6; Adena x1 000 000 000 |
| +3 Dragon Weapon - Two-handed Sword |  | Unlimited; No time limit |  | Valakas' Two-handed Sword x1; Fafurion's Two-handed Sword x1; Antharas' Two-handed Sword x1; Lindvior's Two-handed Sword x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Two-handed Sword x1; Fafurion's Two-handed Sword x1; Antharas' Two-handed Sword x1; Lindvior's Two-handed Sword x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Two-handed Sword x1; Fafurion's Two-handed Sword x1; Antharas' Two-handed Sword x1; Lindvior's Two-handed Sword x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Two-handed Sword x1; Fafurion's Two-handed Sword x1; Antharas' Two-handed Sword x1; Lindvior's Two-handed Sword x1; Aden Essence x6; Adena x1 000 000 000 |
| Dragon Weapon - Two-handed Sword (Sealed) |  | Unlimited; No time limit | Item 105367 25% x1; Item 105328 25% x1; Item 105341 25% x1; Item 105354 25% x1 | Valakas' Two-handed Sword Sealed x1; Fafurion's Two-handed Sword Sealed x1; Antharas' Two-handed Sword Sealed x1; Lindvior's Two-handed Sword Sealed x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Two-handed Sword Sealed x1; Fafurion's Two-handed Sword Sealed x1; Antharas' Two-handed Sword Sealed x1; Lindvior's Two-handed Sword Sealed x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Two-handed Sword Sealed x1; Fafurion's Two-handed Sword Sealed x1; Antharas' Two-handed Sword Sealed x1; Lindvior's Two-handed Sword Sealed x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Two-handed Sword Sealed x1; Fafurion's Two-handed Sword Sealed x1; Antharas' Two-handed Sword Sealed x1; Lindvior's Two-handed Sword Sealed x1; Aden Essence x6; Adena x1 000 000 000 |
| +1 Dragon Weapon - Two-handed Sword (Sealed) |  | Unlimited; No time limit |  | Valakas' Two-handed Sword Sealed x1; Fafurion's Two-handed Sword Sealed x1; Antharas' Two-handed Sword Sealed x1; Lindvior's Two-handed Sword Sealed x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Two-handed Sword Sealed x1; Fafurion's Two-handed Sword Sealed x1; Antharas' Two-handed Sword Sealed x1; Lindvior's Two-handed Sword Sealed x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Two-handed Sword Sealed x1; Fafurion's Two-handed Sword Sealed x1; Antharas' Two-handed Sword Sealed x1; Lindvior's Two-handed Sword Sealed x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Two-handed Sword Sealed x1; Fafurion's Two-handed Sword Sealed x1; Antharas' Two-handed Sword Sealed x1; Lindvior's Two-handed Sword Sealed x1; Aden Essence x6; Adena x1 000 000 000 |
| +2 Dragon Weapon - Two-handed Sword (Sealed) |  | Unlimited; No time limit |  | Valakas' Two-handed Sword Sealed x1; Fafurion's Two-handed Sword Sealed x1; Antharas' Two-handed Sword Sealed x1; Lindvior's Two-handed Sword Sealed x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Two-handed Sword Sealed x1; Fafurion's Two-handed Sword Sealed x1; Antharas' Two-handed Sword Sealed x1; Lindvior's Two-handed Sword Sealed x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Two-handed Sword Sealed x1; Fafurion's Two-handed Sword Sealed x1; Antharas' Two-handed Sword Sealed x1; Lindvior's Two-handed Sword Sealed x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Two-handed Sword Sealed x1; Fafurion's Two-handed Sword Sealed x1; Antharas' Two-handed Sword Sealed x1; Lindvior's Two-handed Sword Sealed x1; Aden Essence x6; Adena x1 000 000 000 |
| +3 Dragon Weapon - Two-handed Sword (Sealed) |  | Unlimited; No time limit |  | Valakas' Two-handed Sword Sealed x1; Fafurion's Two-handed Sword Sealed x1; Antharas' Two-handed Sword Sealed x1; Lindvior's Two-handed Sword Sealed x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Two-handed Sword Sealed x1; Fafurion's Two-handed Sword Sealed x1; Antharas' Two-handed Sword Sealed x1; Lindvior's Two-handed Sword Sealed x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Two-handed Sword Sealed x1; Fafurion's Two-handed Sword Sealed x1; Antharas' Two-handed Sword Sealed x1; Lindvior's Two-handed Sword Sealed x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Two-handed Sword Sealed x1; Fafurion's Two-handed Sword Sealed x1; Antharas' Two-handed Sword Sealed x1; Lindvior's Two-handed Sword Sealed x1; Aden Essence x6; Adena x1 000 000 000 |

- ⬜ Crafting costs differ by server
- ⬜ Essence

**Special**

| Product | Category | Limit | Result (item ID, chance, amount) | Crafting fee |
|---|---|---|---|---|
| Dragon Weapon Pack - Dual Swords | Weapons/ / armor Dragon weapon type | Unlimited; No time limit | Item 103884 25% x1; Item 103842 25% x1; Item 103856 25% x1; Item 103870 25% x1 | Valakas' Dual Swords x1; Fafurion Dual Swords x1; Antharas Dual Swords x1; Lindvior's Dual Swords x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Dual Swords x1; Fafurion Dual Swords x1; Antharas Dual Swords x1; Lindvior's Dual Swords x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Dual Swords x1; Fafurion Dual Swords x1; Antharas Dual Swords x1; Lindvior's Dual Swords x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Dual Swords x1; Fafurion Dual Swords x1; Antharas Dual Swords x1; Lindvior's Dual Swords x1; Aden Essence x6; Adena x7 000 000 000 |
| +1 Dragon Weapon Pack - Dual Swords | Weapons/ / armor Dragon weapon type | Unlimited; No time limit |  | Valakas' Dual Swords x1; Fafurion Dual Swords x1; Antharas Dual Swords x1; Lindvior's Dual Swords x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Dual Swords x1; Fafurion Dual Swords x1; Antharas Dual Swords x1; Lindvior's Dual Swords x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Dual Swords x1; Fafurion Dual Swords x1; Antharas Dual Swords x1; Lindvior's Dual Swords x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Dual Swords x1; Fafurion Dual Swords x1; Antharas Dual Swords x1; Lindvior's Dual Swords x1; Aden Essence x6; Adena x7 000 000 000 |
| +2 Dragon Weapon Pack - Dual Swords | Weapons/ / armor Dragon weapon type | Unlimited; No time limit |  | Valakas' Dual Swords x1; Fafurion Dual Swords x1; Antharas Dual Swords x1; Lindvior's Dual Swords x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Dual Swords x1; Fafurion Dual Swords x1; Antharas Dual Swords x1; Lindvior's Dual Swords x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Dual Swords x1; Fafurion Dual Swords x1; Antharas Dual Swords x1; Lindvior's Dual Swords x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Dual Swords x1; Fafurion Dual Swords x1; Antharas Dual Swords x1; Lindvior's Dual Swords x1; Aden Essence x6; Adena x7 000 000 000 |
| +3 Dragon Weapon Pack - Dual Swords | Weapons/ / armor Dragon weapon type | Unlimited; No time limit |  | Valakas' Dual Swords x1; Fafurion Dual Swords x1; Antharas Dual Swords x1; Lindvior's Dual Swords x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Dual Swords x1; Fafurion Dual Swords x1; Antharas Dual Swords x1; Lindvior's Dual Swords x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Dual Swords x1; Fafurion Dual Swords x1; Antharas Dual Swords x1; Lindvior's Dual Swords x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Dual Swords x1; Fafurion Dual Swords x1; Antharas Dual Swords x1; Lindvior's Dual Swords x1; Aden Essence x6; Adena x7 000 000 000 |
| Dragon Weapon Pack - Dual Swords (Sealed) | Weapons/ / armor Dragon weapon type | Unlimited; No time limit | Item 105374 25% x1; Item 105335 25% x1; Item 105348 25% x1; Item 105361 25% x1 | Valakas' Dual Swords Sealed x1; Fafurion Dual Swords Sealed x1; Antharas Dual Swords Sealed x1; Lindvior's Dual Swords Sealed x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Dual Swords Sealed x1; Fafurion Dual Swords Sealed x1; Antharas Dual Swords Sealed x1; Lindvior's Dual Swords Sealed x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Dual Swords Sealed x1; Fafurion Dual Swords Sealed x1; Antharas Dual Swords Sealed x1; Lindvior's Dual Swords Sealed x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Dual Swords Sealed x1; Fafurion Dual Swords Sealed x1; Antharas Dual Swords Sealed x1; Lindvior's Dual Swords Sealed x1; Aden Essence x6; Adena x7 000 000 000 |
| +1 Dragon Weapon Pack - Dual Swords (Sealed) | Weapons/ / armor Dragon weapon type | Unlimited; No time limit |  | Valakas' Dual Swords Sealed x1; Fafurion Dual Swords Sealed x1; Antharas Dual Swords Sealed x1; Lindvior's Dual Swords Sealed x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Dual Swords Sealed x1; Fafurion Dual Swords Sealed x1; Antharas Dual Swords Sealed x1; Lindvior's Dual Swords Sealed x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Dual Swords Sealed x1; Fafurion Dual Swords Sealed x1; Antharas Dual Swords Sealed x1; Lindvior's Dual Swords Sealed x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Dual Swords Sealed x1; Fafurion Dual Swords Sealed x1; Antharas Dual Swords Sealed x1; Lindvior's Dual Swords Sealed x1; Aden Essence x6; Adena x7 000 000 000 |
| +2 Dragon Weapon Pack - Dual Swords (Sealed) | Weapons/ / armor Dragon weapon type | Unlimited; No time limit |  | Valakas' Dual Swords Sealed x1; Fafurion Dual Swords Sealed x1; Antharas Dual Swords Sealed x1; Lindvior's Dual Swords Sealed x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Dual Swords Sealed x1; Fafurion Dual Swords Sealed x1; Antharas Dual Swords Sealed x1; Lindvior's Dual Swords Sealed x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Dual Swords Sealed x1; Fafurion Dual Swords Sealed x1; Antharas Dual Swords Sealed x1; Lindvior's Dual Swords Sealed x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Dual Swords Sealed x1; Fafurion Dual Swords Sealed x1; Antharas Dual Swords Sealed x1; Lindvior's Dual Swords Sealed x1; Aden Essence x6; Adena x7 000 000 000 |
| +3 Dragon Weapon Pack - Dual Swords (Sealed) | Weapons/ / armor Dragon weapon type | Unlimited; No time limit |  | Valakas' Dual Swords Sealed x1; Fafurion Dual Swords Sealed x1; Antharas Dual Swords Sealed x1; Lindvior's Dual Swords Sealed x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Dual Swords Sealed x1; Fafurion Dual Swords Sealed x1; Antharas Dual Swords Sealed x1; Lindvior's Dual Swords Sealed x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Dual Swords Sealed x1; Fafurion Dual Swords Sealed x1; Antharas Dual Swords Sealed x1; Lindvior's Dual Swords Sealed x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Dual Swords Sealed x1; Fafurion Dual Swords Sealed x1; Antharas Dual Swords Sealed x1; Lindvior's Dual Swords Sealed x1; Aden Essence x6; Adena x7 000 000 000 |
| Product | Category | Limit | Result (item ID, chance, amount) | Crafting fee |
|---|---|---|---|---|
| Dragon Weapon Pack - Dual Swords |  | Unlimited; No time limit | Item 103884 25% x1; Item 103842 25% x1; Item 103856 25% x1; Item 103870 25% x1 | Valakas' Dual Swords x1; Fafurion Dual Swords x1; Antharas Dual Swords x1; Lindvior's Dual Swords x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Dual Swords x1; Fafurion Dual Swords x1; Antharas Dual Swords x1; Lindvior's Dual Swords x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Dual Swords x1; Fafurion Dual Swords x1; Antharas Dual Swords x1; Lindvior's Dual Swords x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Dual Swords x1; Fafurion Dual Swords x1; Antharas Dual Swords x1; Lindvior's Dual Swords x1; Aden Essence x6; Adena x1 000 000 000 |
| +1 Dragon Weapon Pack - Dual Swords |  | Unlimited; No time limit |  | Valakas' Dual Swords x1; Fafurion Dual Swords x1; Antharas Dual Swords x1; Lindvior's Dual Swords x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Dual Swords x1; Fafurion Dual Swords x1; Antharas Dual Swords x1; Lindvior's Dual Swords x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Dual Swords x1; Fafurion Dual Swords x1; Antharas Dual Swords x1; Lindvior's Dual Swords x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Dual Swords x1; Fafurion Dual Swords x1; Antharas Dual Swords x1; Lindvior's Dual Swords x1; Aden Essence x6; Adena x1 000 000 000 |
| +2 Dragon Weapon Pack - Dual Swords |  | Unlimited; No time limit |  | Valakas' Dual Swords x1; Fafurion Dual Swords x1; Antharas Dual Swords x1; Lindvior's Dual Swords x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Dual Swords x1; Fafurion Dual Swords x1; Antharas Dual Swords x1; Lindvior's Dual Swords x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Dual Swords x1; Fafurion Dual Swords x1; Antharas Dual Swords x1; Lindvior's Dual Swords x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Dual Swords x1; Fafurion Dual Swords x1; Antharas Dual Swords x1; Lindvior's Dual Swords x1; Aden Essence x6; Adena x1 000 000 000 |
| +3 Dragon Weapon Pack - Dual Swords |  | Unlimited; No time limit |  | Valakas' Dual Swords x1; Fafurion Dual Swords x1; Antharas Dual Swords x1; Lindvior's Dual Swords x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Dual Swords x1; Fafurion Dual Swords x1; Antharas Dual Swords x1; Lindvior's Dual Swords x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Dual Swords x1; Fafurion Dual Swords x1; Antharas Dual Swords x1; Lindvior's Dual Swords x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Dual Swords x1; Fafurion Dual Swords x1; Antharas Dual Swords x1; Lindvior's Dual Swords x1; Aden Essence x6; Adena x1 000 000 000 |
| Dragon Weapon Pack - Dual Swords (Sealed) |  | Unlimited; No time limit | Item 105374 25% x1; Item 105335 25% x1; Item 105348 25% x1; Item 105361 25% x1 | Valakas' Dual Swords Sealed x1; Fafurion Dual Swords Sealed x1; Antharas Dual Swords Sealed x1; Lindvior's Dual Swords Sealed x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Dual Swords Sealed x1; Fafurion Dual Swords Sealed x1; Antharas Dual Swords Sealed x1; Lindvior's Dual Swords Sealed x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Dual Swords Sealed x1; Fafurion Dual Swords Sealed x1; Antharas Dual Swords Sealed x1; Lindvior's Dual Swords Sealed x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Dual Swords Sealed x1; Fafurion Dual Swords Sealed x1; Antharas Dual Swords Sealed x1; Lindvior's Dual Swords Sealed x1; Aden Essence x6; Adena x1 000 000 000 |
| +1 Dragon Weapon Pack - Dual Swords (Sealed) |  | Unlimited; No time limit |  | Valakas' Dual Swords Sealed x1; Fafurion Dual Swords Sealed x1; Antharas Dual Swords Sealed x1; Lindvior's Dual Swords Sealed x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Dual Swords Sealed x1; Fafurion Dual Swords Sealed x1; Antharas Dual Swords Sealed x1; Lindvior's Dual Swords Sealed x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Dual Swords Sealed x1; Fafurion Dual Swords Sealed x1; Antharas Dual Swords Sealed x1; Lindvior's Dual Swords Sealed x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Dual Swords Sealed x1; Fafurion Dual Swords Sealed x1; Antharas Dual Swords Sealed x1; Lindvior's Dual Swords Sealed x1; Aden Essence x6; Adena x1 000 000 000 |
| +2 Dragon Weapon Pack - Dual Swords (Sealed) |  | Unlimited; No time limit |  | Valakas' Dual Swords Sealed x1; Fafurion Dual Swords Sealed x1; Antharas Dual Swords Sealed x1; Lindvior's Dual Swords Sealed x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Dual Swords Sealed x1; Fafurion Dual Swords Sealed x1; Antharas Dual Swords Sealed x1; Lindvior's Dual Swords Sealed x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Dual Swords Sealed x1; Fafurion Dual Swords Sealed x1; Antharas Dual Swords Sealed x1; Lindvior's Dual Swords Sealed x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Dual Swords Sealed x1; Fafurion Dual Swords Sealed x1; Antharas Dual Swords Sealed x1; Lindvior's Dual Swords Sealed x1; Aden Essence x6; Adena x1 000 000 000 |
| +3 Dragon Weapon Pack - Dual Swords (Sealed) |  | Unlimited; No time limit |  | Valakas' Dual Swords Sealed x1; Fafurion Dual Swords Sealed x1; Antharas Dual Swords Sealed x1; Lindvior's Dual Swords Sealed x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Dual Swords Sealed x1; Fafurion Dual Swords Sealed x1; Antharas Dual Swords Sealed x1; Lindvior's Dual Swords Sealed x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Dual Swords Sealed x1; Fafurion Dual Swords Sealed x1; Antharas Dual Swords Sealed x1; Lindvior's Dual Swords Sealed x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Dual Swords Sealed x1; Fafurion Dual Swords Sealed x1; Antharas Dual Swords Sealed x1; Lindvior's Dual Swords Sealed x1; Aden Essence x6; Adena x1 000 000 000 |

- ⬜ Crafting costs differ by server
- ⬜ Essence

**Special**

| Product | Category | Limit | Result (item ID, chance, amount) | Crafting fee |
|---|---|---|---|---|
| Dragon Weapon - Spear | Weapons/ / armor Dragon weapon type | Unlimited; No time limit | Item 103879 25% x1; Item 103837 25% x1; Item 103851 25% x1; Item 103865 25% x1 | Valakas' Spear x1; Fafurion's Spear x1; Antharas' Spear x1; Lindvior's Spear x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Spear x1; Fafurion's Spear x1; Antharas' Spear x1; Lindvior's Spear x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Spear x1; Fafurion's Spear x1; Antharas' Spear x1; Lindvior's Spear x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Spear x1; Fafurion's Spear x1; Antharas' Spear x1; Lindvior's Spear x1; Aden Essence x6; Adena x7 000 000 000 |
| +1 Dragon Weapon - Spear | Weapons/ / armor Dragon weapon type | Unlimited; No time limit |  | Valakas' Spear x1; Fafurion's Spear x1; Antharas' Spear x1; Lindvior's Spear x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Spear x1; Fafurion's Spear x1; Antharas' Spear x1; Lindvior's Spear x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Spear x1; Fafurion's Spear x1; Antharas' Spear x1; Lindvior's Spear x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Spear x1; Fafurion's Spear x1; Antharas' Spear x1; Lindvior's Spear x1; Aden Essence x6; Adena x7 000 000 000 |
| +2 Dragon Weapon - Spear | Weapons/ / armor Dragon weapon type | Unlimited; No time limit |  | Valakas' Spear x1; Fafurion's Spear x1; Antharas' Spear x1; Lindvior's Spear x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Spear x1; Fafurion's Spear x1; Antharas' Spear x1; Lindvior's Spear x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Spear x1; Fafurion's Spear x1; Antharas' Spear x1; Lindvior's Spear x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Spear x1; Fafurion's Spear x1; Antharas' Spear x1; Lindvior's Spear x1; Aden Essence x6; Adena x7 000 000 000 |
| +3 Dragon Weapon - Spear | Weapons/ / armor Dragon weapon type | Unlimited; No time limit |  | Valakas' Spear x1; Fafurion's Spear x1; Antharas' Spear x1; Lindvior's Spear x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Spear x1; Fafurion's Spear x1; Antharas' Spear x1; Lindvior's Spear x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Spear x1; Fafurion's Spear x1; Antharas' Spear x1; Lindvior's Spear x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Spear x1; Fafurion's Spear x1; Antharas' Spear x1; Lindvior's Spear x1; Aden Essence x6; Adena x7 000 000 000 |
| Dragon Weapon - Spear (Sealed) | Weapons/ / armor Dragon weapon type | Unlimited; No time limit | Item 105369 25% x1; Item 105330 25% x1; Item 105343 25% x1; Item 105356 25% x1 | Valakas' Spear Sealed x1; Fafurion's Spear Sealed x1; Antharas' Spear Sealed x1; Lindvior's Spear Sealed x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Spear Sealed x1; Fafurion's Spear Sealed x1; Antharas' Spear Sealed x1; Lindvior's Spear Sealed x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Spear Sealed x1; Fafurion's Spear Sealed x1; Antharas' Spear Sealed x1; Lindvior's Spear Sealed x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Spear Sealed x1; Fafurion's Spear Sealed x1; Antharas' Spear Sealed x1; Lindvior's Spear Sealed x1; Aden Essence x6; Adena x7 000 000 000 |
| +1 Dragon Weapon - Spear (Sealed) | Weapons/ / armor Dragon weapon type | Unlimited; No time limit |  | Valakas' Spear Sealed x1; Fafurion's Spear Sealed x1; Antharas' Spear Sealed x1; Lindvior's Spear Sealed x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Spear Sealed x1; Fafurion's Spear Sealed x1; Antharas' Spear Sealed x1; Lindvior's Spear Sealed x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Spear Sealed x1; Fafurion's Spear Sealed x1; Antharas' Spear Sealed x1; Lindvior's Spear Sealed x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Spear Sealed x1; Fafurion's Spear Sealed x1; Antharas' Spear Sealed x1; Lindvior's Spear Sealed x1; Aden Essence x6; Adena x7 000 000 000 |
| +2 Dragon Weapon - Spear (Sealed) | Weapons/ / armor Dragon weapon type | Unlimited; No time limit |  | Valakas' Spear Sealed x1; Fafurion's Spear Sealed x1; Antharas' Spear Sealed x1; Lindvior's Spear Sealed x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Spear Sealed x1; Fafurion's Spear Sealed x1; Antharas' Spear Sealed x1; Lindvior's Spear Sealed x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Spear Sealed x1; Fafurion's Spear Sealed x1; Antharas' Spear Sealed x1; Lindvior's Spear Sealed x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Spear Sealed x1; Fafurion's Spear Sealed x1; Antharas' Spear Sealed x1; Lindvior's Spear Sealed x1; Aden Essence x6; Adena x7 000 000 000 |
| +3 Dragon Weapon - Spear (Sealed) | Weapons/ / armor Dragon weapon type | Unlimited; No time limit |  | Valakas' Spear Sealed x1; Fafurion's Spear Sealed x1; Antharas' Spear Sealed x1; Lindvior's Spear Sealed x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Spear Sealed x1; Fafurion's Spear Sealed x1; Antharas' Spear Sealed x1; Lindvior's Spear Sealed x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Spear Sealed x1; Fafurion's Spear Sealed x1; Antharas' Spear Sealed x1; Lindvior's Spear Sealed x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Spear Sealed x1; Fafurion's Spear Sealed x1; Antharas' Spear Sealed x1; Lindvior's Spear Sealed x1; Aden Essence x6; Adena x7 000 000 000 |
| Product | Category | Limit | Result (item ID, chance, amount) | Crafting fee |
|---|---|---|---|---|
| Dragon Weapon - Spear |  | Unlimited; No time limit | Item 103879 25% x1; Item 103837 25% x1; Item 103851 25% x1; Item 103865 25% x1 | Valakas' Spear x1; Fafurion's Spear x1; Antharas' Spear x1; Lindvior's Spear x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Spear x1; Fafurion's Spear x1; Antharas' Spear x1; Lindvior's Spear x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Spear x1; Fafurion's Spear x1; Antharas' Spear x1; Lindvior's Spear x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Spear x1; Fafurion's Spear x1; Antharas' Spear x1; Lindvior's Spear x1; Aden Essence x6; Adena x1 000 000 000 |
| +1 Dragon Weapon - Spear |  | Unlimited; No time limit |  | Valakas' Spear x1; Fafurion's Spear x1; Antharas' Spear x1; Lindvior's Spear x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Spear x1; Fafurion's Spear x1; Antharas' Spear x1; Lindvior's Spear x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Spear x1; Fafurion's Spear x1; Antharas' Spear x1; Lindvior's Spear x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Spear x1; Fafurion's Spear x1; Antharas' Spear x1; Lindvior's Spear x1; Aden Essence x6; Adena x1 000 000 000 |
| +2 Dragon Weapon - Spear |  | Unlimited; No time limit |  | Valakas' Spear x1; Fafurion's Spear x1; Antharas' Spear x1; Lindvior's Spear x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Spear x1; Fafurion's Spear x1; Antharas' Spear x1; Lindvior's Spear x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Spear x1; Fafurion's Spear x1; Antharas' Spear x1; Lindvior's Spear x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Spear x1; Fafurion's Spear x1; Antharas' Spear x1; Lindvior's Spear x1; Aden Essence x6; Adena x1 000 000 000 |
| +3 Dragon Weapon - Spear |  | Unlimited; No time limit |  | Valakas' Spear x1; Fafurion's Spear x1; Antharas' Spear x1; Lindvior's Spear x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Spear x1; Fafurion's Spear x1; Antharas' Spear x1; Lindvior's Spear x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Spear x1; Fafurion's Spear x1; Antharas' Spear x1; Lindvior's Spear x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Spear x1; Fafurion's Spear x1; Antharas' Spear x1; Lindvior's Spear x1; Aden Essence x6; Adena x1 000 000 000 |
| Dragon Weapon - Spear (Sealed) |  | Unlimited; No time limit | Item 105369 25% x1; Item 105330 25% x1; Item 105343 25% x1; Item 105356 25% x1 | Valakas' Spear Sealed x1; Fafurion's Spear Sealed x1; Antharas' Spear Sealed x1; Lindvior's Spear Sealed x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Spear Sealed x1; Fafurion's Spear Sealed x1; Antharas' Spear Sealed x1; Lindvior's Spear Sealed x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Spear Sealed x1; Fafurion's Spear Sealed x1; Antharas' Spear Sealed x1; Lindvior's Spear Sealed x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Spear Sealed x1; Fafurion's Spear Sealed x1; Antharas' Spear Sealed x1; Lindvior's Spear Sealed x1; Aden Essence x6; Adena x1 000 000 000 |
| +1 Dragon Weapon - Spear (Sealed) |  | Unlimited; No time limit |  | Valakas' Spear Sealed x1; Fafurion's Spear Sealed x1; Antharas' Spear Sealed x1; Lindvior's Spear Sealed x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Spear Sealed x1; Fafurion's Spear Sealed x1; Antharas' Spear Sealed x1; Lindvior's Spear Sealed x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Spear Sealed x1; Fafurion's Spear Sealed x1; Antharas' Spear Sealed x1; Lindvior's Spear Sealed x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Spear Sealed x1; Fafurion's Spear Sealed x1; Antharas' Spear Sealed x1; Lindvior's Spear Sealed x1; Aden Essence x6; Adena x1 000 000 000 |
| +2 Dragon Weapon - Spear (Sealed) |  | Unlimited; No time limit |  | Valakas' Spear Sealed x1; Fafurion's Spear Sealed x1; Antharas' Spear Sealed x1; Lindvior's Spear Sealed x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Spear Sealed x1; Fafurion's Spear Sealed x1; Antharas' Spear Sealed x1; Lindvior's Spear Sealed x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Spear Sealed x1; Fafurion's Spear Sealed x1; Antharas' Spear Sealed x1; Lindvior's Spear Sealed x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Spear Sealed x1; Fafurion's Spear Sealed x1; Antharas' Spear Sealed x1; Lindvior's Spear Sealed x1; Aden Essence x6; Adena x1 000 000 000 |
| +3 Dragon Weapon - Spear (Sealed) |  | Unlimited; No time limit |  | Valakas' Spear Sealed x1; Fafurion's Spear Sealed x1; Antharas' Spear Sealed x1; Lindvior's Spear Sealed x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Spear Sealed x1; Fafurion's Spear Sealed x1; Antharas' Spear Sealed x1; Lindvior's Spear Sealed x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Spear Sealed x1; Fafurion's Spear Sealed x1; Antharas' Spear Sealed x1; Lindvior's Spear Sealed x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Spear Sealed x1; Fafurion's Spear Sealed x1; Antharas' Spear Sealed x1; Lindvior's Spear Sealed x1; Aden Essence x6; Adena x1 000 000 000 |

- ⬜ Crafting costs differ by server
- ⬜ Essence

**Special**

| Product | Category | Limit | Result (item ID, chance, amount) | Crafting fee |
|---|---|---|---|---|
| Dragon Weapon - Axe | Weapons/ / armor Dragon weapon type | Unlimited; No time limit | Item 103881 25% x1; Item 103839 25% x1; Item 103853 25% x1; Item 103867 25% x1 | Valakas' Axe x1; Fafurion's Axe x1; Antharas' Axe x1; Lindvior's Axe x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Axe x1; Fafurion's Axe x1; Antharas' Axe x1; Lindvior's Axe x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Axe x1; Fafurion's Axe x1; Antharas' Axe x1; Lindvior's Axe x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Axe x1; Fafurion's Axe x1; Antharas' Axe x1; Lindvior's Axe x1; Aden Essence x6; Adena x7 000 000 000 |
| +1 Dragon Weapon - Axe | Weapons/ / armor Dragon weapon type | Unlimited; No time limit |  | Valakas' Axe x1; Fafurion's Axe x1; Antharas' Axe x1; Lindvior's Axe x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Axe x1; Fafurion's Axe x1; Antharas' Axe x1; Lindvior's Axe x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Axe x1; Fafurion's Axe x1; Antharas' Axe x1; Lindvior's Axe x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Axe x1; Fafurion's Axe x1; Antharas' Axe x1; Lindvior's Axe x1; Aden Essence x6; Adena x7 000 000 000 |
| +2 Dragon Weapon - Axe | Weapons/ / armor Dragon weapon type | Unlimited; No time limit |  | Valakas' Axe x1; Fafurion's Axe x1; Antharas' Axe x1; Lindvior's Axe x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Axe x1; Fafurion's Axe x1; Antharas' Axe x1; Lindvior's Axe x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Axe x1; Fafurion's Axe x1; Antharas' Axe x1; Lindvior's Axe x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Axe x1; Fafurion's Axe x1; Antharas' Axe x1; Lindvior's Axe x1; Aden Essence x6; Adena x7 000 000 000 |
| +3 Dragon Weapon - Axe | Weapons/ / armor Dragon weapon type | Unlimited; No time limit |  | Valakas' Axe x1; Fafurion's Axe x1; Antharas' Axe x1; Lindvior's Axe x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Axe x1; Fafurion's Axe x1; Antharas' Axe x1; Lindvior's Axe x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Axe x1; Fafurion's Axe x1; Antharas' Axe x1; Lindvior's Axe x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Axe x1; Fafurion's Axe x1; Antharas' Axe x1; Lindvior's Axe x1; Aden Essence x6; Adena x7 000 000 000 |
| Dragon Weapon - Axe (Sealed) | Weapons/ / armor Dragon weapon type | Unlimited; No time limit | Item 105371 25% x1; Item 105332 25% x1; Item 105345 25% x1; Item 105358 25% x1 | Valakas' Axe Sealed x1; Fafurion's Axe Sealed x1; Antharas' Axe Sealed x1; Lindvior's Axe Sealed x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Axe Sealed x1; Fafurion's Axe Sealed x1; Antharas' Axe Sealed x1; Lindvior's Axe Sealed x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Axe Sealed x1; Fafurion's Axe Sealed x1; Antharas' Axe Sealed x1; Lindvior's Axe Sealed x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Axe Sealed x1; Fafurion's Axe Sealed x1; Antharas' Axe Sealed x1; Lindvior's Axe Sealed x1; Aden Essence x6; Adena x7 000 000 000 |
| +1 Dragon Weapon - Axe (Sealed) | Weapons/ / armor Dragon weapon type | Unlimited; No time limit |  | Valakas' Axe Sealed x1; Fafurion's Axe Sealed x1; Antharas' Axe Sealed x1; Lindvior's Axe Sealed x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Axe Sealed x1; Fafurion's Axe Sealed x1; Antharas' Axe Sealed x1; Lindvior's Axe Sealed x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Axe Sealed x1; Fafurion's Axe Sealed x1; Antharas' Axe Sealed x1; Lindvior's Axe Sealed x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Axe Sealed x1; Fafurion's Axe Sealed x1; Antharas' Axe Sealed x1; Lindvior's Axe Sealed x1; Aden Essence x6; Adena x7 000 000 000 |
| +2 Dragon Weapon - Axe (Sealed) | Weapons/ / armor Dragon weapon type | Unlimited; No time limit |  | Valakas' Axe Sealed x1; Fafurion's Axe Sealed x1; Antharas' Axe Sealed x1; Lindvior's Axe Sealed x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Axe Sealed x1; Fafurion's Axe Sealed x1; Antharas' Axe Sealed x1; Lindvior's Axe Sealed x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Axe Sealed x1; Fafurion's Axe Sealed x1; Antharas' Axe Sealed x1; Lindvior's Axe Sealed x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Axe Sealed x1; Fafurion's Axe Sealed x1; Antharas' Axe Sealed x1; Lindvior's Axe Sealed x1; Aden Essence x6; Adena x7 000 000 000 |
| +3 Dragon Weapon - Axe (Sealed) | Weapons/ / armor Dragon weapon type | Unlimited; No time limit |  | Valakas' Axe Sealed x1; Fafurion's Axe Sealed x1; Antharas' Axe Sealed x1; Lindvior's Axe Sealed x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Axe Sealed x1; Fafurion's Axe Sealed x1; Antharas' Axe Sealed x1; Lindvior's Axe Sealed x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Axe Sealed x1; Fafurion's Axe Sealed x1; Antharas' Axe Sealed x1; Lindvior's Axe Sealed x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Axe Sealed x1; Fafurion's Axe Sealed x1; Antharas' Axe Sealed x1; Lindvior's Axe Sealed x1; Aden Essence x6; Adena x7 000 000 000 |
| Product | Category | Limit | Result (item ID, chance, amount) | Crafting fee |
|---|---|---|---|---|
| Dragon Weapon - Axe |  | Unlimited; No time limit | Item 103881 25% x1; Item 103839 25% x1; Item 103853 25% x1; Item 103867 25% x1 | Valakas' Axe x1; Fafurion's Axe x1; Antharas' Axe x1; Lindvior's Axe x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Axe x1; Fafurion's Axe x1; Antharas' Axe x1; Lindvior's Axe x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Axe x1; Fafurion's Axe x1; Antharas' Axe x1; Lindvior's Axe x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Axe x1; Fafurion's Axe x1; Antharas' Axe x1; Lindvior's Axe x1; Aden Essence x6; Adena x1 000 000 000 |
| +1 Dragon Weapon - Axe |  | Unlimited; No time limit |  | Valakas' Axe x1; Fafurion's Axe x1; Antharas' Axe x1; Lindvior's Axe x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Axe x1; Fafurion's Axe x1; Antharas' Axe x1; Lindvior's Axe x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Axe x1; Fafurion's Axe x1; Antharas' Axe x1; Lindvior's Axe x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Axe x1; Fafurion's Axe x1; Antharas' Axe x1; Lindvior's Axe x1; Aden Essence x6; Adena x1 000 000 000 |
| +2 Dragon Weapon - Axe |  | Unlimited; No time limit |  | Valakas' Axe x1; Fafurion's Axe x1; Antharas' Axe x1; Lindvior's Axe x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Axe x1; Fafurion's Axe x1; Antharas' Axe x1; Lindvior's Axe x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Axe x1; Fafurion's Axe x1; Antharas' Axe x1; Lindvior's Axe x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Axe x1; Fafurion's Axe x1; Antharas' Axe x1; Lindvior's Axe x1; Aden Essence x6; Adena x1 000 000 000 |
| +3 Dragon Weapon - Axe |  | Unlimited; No time limit |  | Valakas' Axe x1; Fafurion's Axe x1; Antharas' Axe x1; Lindvior's Axe x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Axe x1; Fafurion's Axe x1; Antharas' Axe x1; Lindvior's Axe x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Axe x1; Fafurion's Axe x1; Antharas' Axe x1; Lindvior's Axe x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Axe x1; Fafurion's Axe x1; Antharas' Axe x1; Lindvior's Axe x1; Aden Essence x6; Adena x1 000 000 000 |
| Dragon Weapon - Axe (Sealed) |  | Unlimited; No time limit | Item 105371 25% x1; Item 105332 25% x1; Item 105345 25% x1; Item 105358 25% x1 | Valakas' Axe Sealed x1; Fafurion's Axe Sealed x1; Antharas' Axe Sealed x1; Lindvior's Axe Sealed x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Axe Sealed x1; Fafurion's Axe Sealed x1; Antharas' Axe Sealed x1; Lindvior's Axe Sealed x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Axe Sealed x1; Fafurion's Axe Sealed x1; Antharas' Axe Sealed x1; Lindvior's Axe Sealed x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Axe Sealed x1; Fafurion's Axe Sealed x1; Antharas' Axe Sealed x1; Lindvior's Axe Sealed x1; Aden Essence x6; Adena x1 000 000 000 |
| +1 Dragon Weapon - Axe (Sealed) |  | Unlimited; No time limit |  | Valakas' Axe Sealed x1; Fafurion's Axe Sealed x1; Antharas' Axe Sealed x1; Lindvior's Axe Sealed x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Axe Sealed x1; Fafurion's Axe Sealed x1; Antharas' Axe Sealed x1; Lindvior's Axe Sealed x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Axe Sealed x1; Fafurion's Axe Sealed x1; Antharas' Axe Sealed x1; Lindvior's Axe Sealed x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Axe Sealed x1; Fafurion's Axe Sealed x1; Antharas' Axe Sealed x1; Lindvior's Axe Sealed x1; Aden Essence x6; Adena x1 000 000 000 |
| +2 Dragon Weapon - Axe (Sealed) |  | Unlimited; No time limit |  | Valakas' Axe Sealed x1; Fafurion's Axe Sealed x1; Antharas' Axe Sealed x1; Lindvior's Axe Sealed x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Axe Sealed x1; Fafurion's Axe Sealed x1; Antharas' Axe Sealed x1; Lindvior's Axe Sealed x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Axe Sealed x1; Fafurion's Axe Sealed x1; Antharas' Axe Sealed x1; Lindvior's Axe Sealed x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Axe Sealed x1; Fafurion's Axe Sealed x1; Antharas' Axe Sealed x1; Lindvior's Axe Sealed x1; Aden Essence x6; Adena x1 000 000 000 |
| +3 Dragon Weapon - Axe (Sealed) |  | Unlimited; No time limit |  | Valakas' Axe Sealed x1; Fafurion's Axe Sealed x1; Antharas' Axe Sealed x1; Lindvior's Axe Sealed x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Axe Sealed x1; Fafurion's Axe Sealed x1; Antharas' Axe Sealed x1; Lindvior's Axe Sealed x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Axe Sealed x1; Fafurion's Axe Sealed x1; Antharas' Axe Sealed x1; Lindvior's Axe Sealed x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Axe Sealed x1; Fafurion's Axe Sealed x1; Antharas' Axe Sealed x1; Lindvior's Axe Sealed x1; Aden Essence x6; Adena x1 000 000 000 |

- ⬜ Crafting costs differ by server
- ⬜ Essence

**Special**

| Product | Category | Limit | Result (item ID, chance, amount) | Crafting fee |
|---|---|---|---|---|
| Dragon Weapon - Firearms | Weapons/ / armor Dragon weapon type | Unlimited; No time limit | Item 103885 25% x1; Item 103843 25% x1; Item 103857 25% x1; Item 103871 25% x1 | Valakas' Pistols x1; Fafurion's Pistols x1; Antharas' Pistols x1; Lindvior's Pistols x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Pistols x1; Fafurion's Pistols x1; Antharas' Pistols x1; Lindvior's Pistols x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Pistols x1; Fafurion's Pistols x1; Antharas' Pistols x1; Lindvior's Pistols x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Pistols x1; Fafurion's Pistols x1; Antharas' Pistols x1; Lindvior's Pistols x1; Aden Essence x6; Adena x7 000 000 000 |
| +1 Dragon Weapon - Firearms | Weapons/ / armor Dragon weapon type | Unlimited; No time limit |  | Valakas' Pistols x1; Fafurion's Pistols x1; Antharas' Pistols x1; Lindvior's Pistols x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Pistols x1; Fafurion's Pistols x1; Antharas' Pistols x1; Lindvior's Pistols x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Pistols x1; Fafurion's Pistols x1; Antharas' Pistols x1; Lindvior's Pistols x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Pistols x1; Fafurion's Pistols x1; Antharas' Pistols x1; Lindvior's Pistols x1; Aden Essence x6; Adena x7 000 000 000 |
| +2 Dragon Weapon - Firearms | Weapons/ / armor Dragon weapon type | Unlimited; No time limit |  | Valakas' Pistols x1; Fafurion's Pistols x1; Antharas' Pistols x1; Lindvior's Pistols x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Pistols x1; Fafurion's Pistols x1; Antharas' Pistols x1; Lindvior's Pistols x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Pistols x1; Fafurion's Pistols x1; Antharas' Pistols x1; Lindvior's Pistols x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Pistols x1; Fafurion's Pistols x1; Antharas' Pistols x1; Lindvior's Pistols x1; Aden Essence x6; Adena x7 000 000 000 |
| +3 Dragon Weapon - Firearms | Weapons/ / armor Dragon weapon type | Unlimited; No time limit |  | Valakas' Pistols x1; Fafurion's Pistols x1; Antharas' Pistols x1; Lindvior's Pistols x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Pistols x1; Fafurion's Pistols x1; Antharas' Pistols x1; Lindvior's Pistols x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Pistols x1; Fafurion's Pistols x1; Antharas' Pistols x1; Lindvior's Pistols x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Pistols x1; Fafurion's Pistols x1; Antharas' Pistols x1; Lindvior's Pistols x1; Aden Essence x6; Adena x7 000 000 000 |
| Dragon Weapon - Firearms (Sealed) | Weapons/ / armor Dragon weapon type | Unlimited; No time limit | Item 105375 25% x1; Item 105336 25% x1; Item 105349 25% x1; Item 105362 25% x1 | Valakas' Pistols Sealed x1; Fafurion's Pistols Sealed x1; Antharas' Pistols Sealed x1; Lindvior's Pistols Sealed x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Pistols Sealed x1; Fafurion's Pistols Sealed x1; Antharas' Pistols Sealed x1; Lindvior's Pistols Sealed x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Pistols Sealed x1; Fafurion's Pistols Sealed x1; Antharas' Pistols Sealed x1; Lindvior's Pistols Sealed x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Pistols Sealed x1; Fafurion's Pistols Sealed x1; Antharas' Pistols Sealed x1; Lindvior's Pistols Sealed x1; Aden Essence x6; Adena x7 000 000 000 |
| +1 Dragon Weapon - Firearms (Sealed) | Weapons/ / armor Dragon weapon type | Unlimited; No time limit |  | Valakas' Pistols Sealed x1; Fafurion's Pistols Sealed x1; Antharas' Pistols Sealed x1; Lindvior's Pistols Sealed x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Pistols Sealed x1; Fafurion's Pistols Sealed x1; Antharas' Pistols Sealed x1; Lindvior's Pistols Sealed x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Pistols Sealed x1; Fafurion's Pistols Sealed x1; Antharas' Pistols Sealed x1; Lindvior's Pistols Sealed x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Pistols Sealed x1; Fafurion's Pistols Sealed x1; Antharas' Pistols Sealed x1; Lindvior's Pistols Sealed x1; Aden Essence x6; Adena x7 000 000 000 |
| +2 Dragon Weapon - Firearms (Sealed) | Weapons/ / armor Dragon weapon type | Unlimited; No time limit |  | Valakas' Pistols Sealed x1; Fafurion's Pistols Sealed x1; Antharas' Pistols Sealed x1; Lindvior's Pistols Sealed x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Pistols Sealed x1; Fafurion's Pistols Sealed x1; Antharas' Pistols Sealed x1; Lindvior's Pistols Sealed x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Pistols Sealed x1; Fafurion's Pistols Sealed x1; Antharas' Pistols Sealed x1; Lindvior's Pistols Sealed x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Pistols Sealed x1; Fafurion's Pistols Sealed x1; Antharas' Pistols Sealed x1; Lindvior's Pistols Sealed x1; Aden Essence x6; Adena x7 000 000 000 |
| +3 Dragon Weapon - Firearms (Sealed) | Weapons/ / armor Dragon weapon type | Unlimited; No time limit |  | Valakas' Pistols Sealed x1; Fafurion's Pistols Sealed x1; Antharas' Pistols Sealed x1; Lindvior's Pistols Sealed x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Pistols Sealed x1; Fafurion's Pistols Sealed x1; Antharas' Pistols Sealed x1; Lindvior's Pistols Sealed x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Pistols Sealed x1; Fafurion's Pistols Sealed x1; Antharas' Pistols Sealed x1; Lindvior's Pistols Sealed x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Pistols Sealed x1; Fafurion's Pistols Sealed x1; Antharas' Pistols Sealed x1; Lindvior's Pistols Sealed x1; Aden Essence x6; Adena x7 000 000 000 |
| Product | Category | Limit | Result (item ID, chance, amount) | Crafting fee |
|---|---|---|---|---|
| Dragon Weapon - Firearms |  | Unlimited; No time limit | Item 103885 25% x1; Item 103843 25% x1; Item 103857 25% x1; Item 103871 25% x1 | Valakas' Pistols x1; Fafurion's Pistols x1; Antharas' Pistols x1; Lindvior's Pistols x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Pistols x1; Fafurion's Pistols x1; Antharas' Pistols x1; Lindvior's Pistols x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Pistols x1; Fafurion's Pistols x1; Antharas' Pistols x1; Lindvior's Pistols x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Pistols x1; Fafurion's Pistols x1; Antharas' Pistols x1; Lindvior's Pistols x1; Aden Essence x6; Adena x1 000 000 000 |
| +1 Dragon Weapon - Firearms |  | Unlimited; No time limit |  | Valakas' Pistols x1; Fafurion's Pistols x1; Antharas' Pistols x1; Lindvior's Pistols x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Pistols x1; Fafurion's Pistols x1; Antharas' Pistols x1; Lindvior's Pistols x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Pistols x1; Fafurion's Pistols x1; Antharas' Pistols x1; Lindvior's Pistols x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Pistols x1; Fafurion's Pistols x1; Antharas' Pistols x1; Lindvior's Pistols x1; Aden Essence x6; Adena x1 000 000 000 |
| +2 Dragon Weapon - Firearms |  | Unlimited; No time limit |  | Valakas' Pistols x1; Fafurion's Pistols x1; Antharas' Pistols x1; Lindvior's Pistols x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Pistols x1; Fafurion's Pistols x1; Antharas' Pistols x1; Lindvior's Pistols x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Pistols x1; Fafurion's Pistols x1; Antharas' Pistols x1; Lindvior's Pistols x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Pistols x1; Fafurion's Pistols x1; Antharas' Pistols x1; Lindvior's Pistols x1; Aden Essence x6; Adena x1 000 000 000 |
| +3 Dragon Weapon - Firearms |  | Unlimited; No time limit |  | Valakas' Pistols x1; Fafurion's Pistols x1; Antharas' Pistols x1; Lindvior's Pistols x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Pistols x1; Fafurion's Pistols x1; Antharas' Pistols x1; Lindvior's Pistols x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Pistols x1; Fafurion's Pistols x1; Antharas' Pistols x1; Lindvior's Pistols x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Pistols x1; Fafurion's Pistols x1; Antharas' Pistols x1; Lindvior's Pistols x1; Aden Essence x6; Adena x1 000 000 000 |
| Dragon Weapon - Firearms (Sealed) |  | Unlimited; No time limit | Item 105375 25% x1; Item 105336 25% x1; Item 105349 25% x1; Item 105362 25% x1 | Valakas' Pistols Sealed x1; Fafurion's Pistols Sealed x1; Antharas' Pistols Sealed x1; Lindvior's Pistols Sealed x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Pistols Sealed x1; Fafurion's Pistols Sealed x1; Antharas' Pistols Sealed x1; Lindvior's Pistols Sealed x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Pistols Sealed x1; Fafurion's Pistols Sealed x1; Antharas' Pistols Sealed x1; Lindvior's Pistols Sealed x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Pistols Sealed x1; Fafurion's Pistols Sealed x1; Antharas' Pistols Sealed x1; Lindvior's Pistols Sealed x1; Aden Essence x6; Adena x1 000 000 000 |
| +1 Dragon Weapon - Firearms (Sealed) |  | Unlimited; No time limit |  | Valakas' Pistols Sealed x1; Fafurion's Pistols Sealed x1; Antharas' Pistols Sealed x1; Lindvior's Pistols Sealed x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Pistols Sealed x1; Fafurion's Pistols Sealed x1; Antharas' Pistols Sealed x1; Lindvior's Pistols Sealed x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Pistols Sealed x1; Fafurion's Pistols Sealed x1; Antharas' Pistols Sealed x1; Lindvior's Pistols Sealed x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Pistols Sealed x1; Fafurion's Pistols Sealed x1; Antharas' Pistols Sealed x1; Lindvior's Pistols Sealed x1; Aden Essence x6; Adena x1 000 000 000 |
| +2 Dragon Weapon - Firearms (Sealed) |  | Unlimited; No time limit |  | Valakas' Pistols Sealed x1; Fafurion's Pistols Sealed x1; Antharas' Pistols Sealed x1; Lindvior's Pistols Sealed x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Pistols Sealed x1; Fafurion's Pistols Sealed x1; Antharas' Pistols Sealed x1; Lindvior's Pistols Sealed x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Pistols Sealed x1; Fafurion's Pistols Sealed x1; Antharas' Pistols Sealed x1; Lindvior's Pistols Sealed x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Pistols Sealed x1; Fafurion's Pistols Sealed x1; Antharas' Pistols Sealed x1; Lindvior's Pistols Sealed x1; Aden Essence x6; Adena x1 000 000 000 |
| +3 Dragon Weapon - Firearms (Sealed) |  | Unlimited; No time limit |  | Valakas' Pistols Sealed x1; Fafurion's Pistols Sealed x1; Antharas' Pistols Sealed x1; Lindvior's Pistols Sealed x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Pistols Sealed x1; Fafurion's Pistols Sealed x1; Antharas' Pistols Sealed x1; Lindvior's Pistols Sealed x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Pistols Sealed x1; Fafurion's Pistols Sealed x1; Antharas' Pistols Sealed x1; Lindvior's Pistols Sealed x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Pistols Sealed x1; Fafurion's Pistols Sealed x1; Antharas' Pistols Sealed x1; Lindvior's Pistols Sealed x1; Aden Essence x6; Adena x1 000 000 000 |

- ⬜ Crafting costs differ by server
- ⬜ Essence

**Special**

| Product | Category | Limit | Result (item ID, chance, amount) | Crafting fee |
|---|---|---|---|---|
| Dragon Weapon - Rapier | Weapons/ / armor Dragon weapon type | Unlimited; No time limit | Item 103887 25% x1; Item 103845 25% x1; Item 103859 25% x1; Item 103873 25% x1 | Valakas' Rapier x1; Fafurion's Rapier x1; Antharas' Rapier x1; Lindvior's Rapier x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Rapier x1; Fafurion's Rapier x1; Antharas' Rapier x1; Lindvior's Rapier x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Rapier x1; Fafurion's Rapier x1; Antharas' Rapier x1; Lindvior's Rapier x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Rapier x1; Fafurion's Rapier x1; Antharas' Rapier x1; Lindvior's Rapier x1; Aden Essence x6; Adena x7 000 000 000 |
| +1 Dragon Weapon - Rapier | Weapons/ / armor Dragon weapon type | Unlimited; No time limit |  | Valakas' Rapier x1; Fafurion's Rapier x1; Antharas' Rapier x1; Lindvior's Rapier x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Rapier x1; Fafurion's Rapier x1; Antharas' Rapier x1; Lindvior's Rapier x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Rapier x1; Fafurion's Rapier x1; Antharas' Rapier x1; Lindvior's Rapier x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Rapier x1; Fafurion's Rapier x1; Antharas' Rapier x1; Lindvior's Rapier x1; Aden Essence x6; Adena x7 000 000 000 |
| +2 Dragon Weapon - Rapier | Weapons/ / armor Dragon weapon type | Unlimited; No time limit |  | Valakas' Rapier x1; Fafurion's Rapier x1; Antharas' Rapier x1; Lindvior's Rapier x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Rapier x1; Fafurion's Rapier x1; Antharas' Rapier x1; Lindvior's Rapier x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Rapier x1; Fafurion's Rapier x1; Antharas' Rapier x1; Lindvior's Rapier x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Rapier x1; Fafurion's Rapier x1; Antharas' Rapier x1; Lindvior's Rapier x1; Aden Essence x6; Adena x7 000 000 000 |
| +3 Dragon Weapon - Rapier | Weapons/ / armor Dragon weapon type | Unlimited; No time limit |  | Valakas' Rapier x1; Fafurion's Rapier x1; Antharas' Rapier x1; Lindvior's Rapier x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Rapier x1; Fafurion's Rapier x1; Antharas' Rapier x1; Lindvior's Rapier x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Rapier x1; Fafurion's Rapier x1; Antharas' Rapier x1; Lindvior's Rapier x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Rapier x1; Fafurion's Rapier x1; Antharas' Rapier x1; Lindvior's Rapier x1; Aden Essence x6; Adena x7 000 000 000 |
| Dragon Weapon - Rapier (Sealed) | Weapons/ / armor Dragon weapon type | Unlimited; No time limit | Item 105377 25% x1; Item 105338 25% x1; Item 105351 25% x1; Item 105364 25% x1 | Valakas' Rapier Sealed x1; Fafurion's Rapier Sealed x1; Antharas' Rapier Sealed x1; Lindvior's Rapier Sealed x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Rapier Sealed x1; Fafurion's Rapier Sealed x1; Antharas' Rapier Sealed x1; Lindvior's Rapier Sealed x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Rapier Sealed x1; Fafurion's Rapier Sealed x1; Antharas' Rapier Sealed x1; Lindvior's Rapier Sealed x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Rapier Sealed x1; Fafurion's Rapier Sealed x1; Antharas' Rapier Sealed x1; Lindvior's Rapier Sealed x1; Aden Essence x6; Adena x7 000 000 000 |
| +1 Dragon Weapon - Rapier (Sealed) | Weapons/ / armor Dragon weapon type | Unlimited; No time limit |  | Valakas' Rapier Sealed x1; Fafurion's Rapier Sealed x1; Antharas' Rapier Sealed x1; Lindvior's Rapier Sealed x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Rapier Sealed x1; Fafurion's Rapier Sealed x1; Antharas' Rapier Sealed x1; Lindvior's Rapier Sealed x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Rapier Sealed x1; Fafurion's Rapier Sealed x1; Antharas' Rapier Sealed x1; Lindvior's Rapier Sealed x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Rapier Sealed x1; Fafurion's Rapier Sealed x1; Antharas' Rapier Sealed x1; Lindvior's Rapier Sealed x1; Aden Essence x6; Adena x7 000 000 000 |
| +2 Dragon Weapon - Rapier (Sealed) | Weapons/ / armor Dragon weapon type | Unlimited; No time limit |  | Valakas' Rapier Sealed x1; Fafurion's Rapier Sealed x1; Antharas' Rapier Sealed x1; Lindvior's Rapier Sealed x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Rapier Sealed x1; Fafurion's Rapier Sealed x1; Antharas' Rapier Sealed x1; Lindvior's Rapier Sealed x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Rapier Sealed x1; Fafurion's Rapier Sealed x1; Antharas' Rapier Sealed x1; Lindvior's Rapier Sealed x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Rapier Sealed x1; Fafurion's Rapier Sealed x1; Antharas' Rapier Sealed x1; Lindvior's Rapier Sealed x1; Aden Essence x6; Adena x7 000 000 000 |
| +3 Dragon Weapon - Rapier (Sealed) | Weapons/ / armor Dragon weapon type | Unlimited; No time limit |  | Valakas' Rapier Sealed x1; Fafurion's Rapier Sealed x1; Antharas' Rapier Sealed x1; Lindvior's Rapier Sealed x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Rapier Sealed x1; Fafurion's Rapier Sealed x1; Antharas' Rapier Sealed x1; Lindvior's Rapier Sealed x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Rapier Sealed x1; Fafurion's Rapier Sealed x1; Antharas' Rapier Sealed x1; Lindvior's Rapier Sealed x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Rapier Sealed x1; Fafurion's Rapier Sealed x1; Antharas' Rapier Sealed x1; Lindvior's Rapier Sealed x1; Aden Essence x6; Adena x7 000 000 000 |
| Product | Category | Limit | Result (item ID, chance, amount) | Crafting fee |
|---|---|---|---|---|
| Dragon Weapon - Rapier |  | Unlimited; No time limit | Item 103887 25% x1; Item 103845 25% x1; Item 103859 25% x1; Item 103873 25% x1 | Valakas' Rapier x1; Fafurion's Rapier x1; Antharas' Rapier x1; Lindvior's Rapier x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Rapier x1; Fafurion's Rapier x1; Antharas' Rapier x1; Lindvior's Rapier x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Rapier x1; Fafurion's Rapier x1; Antharas' Rapier x1; Lindvior's Rapier x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Rapier x1; Fafurion's Rapier x1; Antharas' Rapier x1; Lindvior's Rapier x1; Aden Essence x6; Adena x1 000 000 000 |
| +1 Dragon Weapon - Rapier |  | Unlimited; No time limit |  | Valakas' Rapier x1; Fafurion's Rapier x1; Antharas' Rapier x1; Lindvior's Rapier x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Rapier x1; Fafurion's Rapier x1; Antharas' Rapier x1; Lindvior's Rapier x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Rapier x1; Fafurion's Rapier x1; Antharas' Rapier x1; Lindvior's Rapier x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Rapier x1; Fafurion's Rapier x1; Antharas' Rapier x1; Lindvior's Rapier x1; Aden Essence x6; Adena x1 000 000 000 |
| +2 Dragon Weapon - Rapier |  | Unlimited; No time limit |  | Valakas' Rapier x1; Fafurion's Rapier x1; Antharas' Rapier x1; Lindvior's Rapier x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Rapier x1; Fafurion's Rapier x1; Antharas' Rapier x1; Lindvior's Rapier x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Rapier x1; Fafurion's Rapier x1; Antharas' Rapier x1; Lindvior's Rapier x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Rapier x1; Fafurion's Rapier x1; Antharas' Rapier x1; Lindvior's Rapier x1; Aden Essence x6; Adena x1 000 000 000 |
| +3 Dragon Weapon - Rapier |  | Unlimited; No time limit |  | Valakas' Rapier x1; Fafurion's Rapier x1; Antharas' Rapier x1; Lindvior's Rapier x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Rapier x1; Fafurion's Rapier x1; Antharas' Rapier x1; Lindvior's Rapier x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Rapier x1; Fafurion's Rapier x1; Antharas' Rapier x1; Lindvior's Rapier x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Rapier x1; Fafurion's Rapier x1; Antharas' Rapier x1; Lindvior's Rapier x1; Aden Essence x6; Adena x1 000 000 000 |
| Dragon Weapon - Rapier (Sealed) |  | Unlimited; No time limit | Item 105377 25% x1; Item 105338 25% x1; Item 105351 25% x1; Item 105364 25% x1 | Valakas' Rapier Sealed x1; Fafurion's Rapier Sealed x1; Antharas' Rapier Sealed x1; Lindvior's Rapier Sealed x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Rapier Sealed x1; Fafurion's Rapier Sealed x1; Antharas' Rapier Sealed x1; Lindvior's Rapier Sealed x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Rapier Sealed x1; Fafurion's Rapier Sealed x1; Antharas' Rapier Sealed x1; Lindvior's Rapier Sealed x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Rapier Sealed x1; Fafurion's Rapier Sealed x1; Antharas' Rapier Sealed x1; Lindvior's Rapier Sealed x1; Aden Essence x6; Adena x1 000 000 000 |
| +1 Dragon Weapon - Rapier (Sealed) |  | Unlimited; No time limit |  | Valakas' Rapier Sealed x1; Fafurion's Rapier Sealed x1; Antharas' Rapier Sealed x1; Lindvior's Rapier Sealed x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Rapier Sealed x1; Fafurion's Rapier Sealed x1; Antharas' Rapier Sealed x1; Lindvior's Rapier Sealed x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Rapier Sealed x1; Fafurion's Rapier Sealed x1; Antharas' Rapier Sealed x1; Lindvior's Rapier Sealed x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Rapier Sealed x1; Fafurion's Rapier Sealed x1; Antharas' Rapier Sealed x1; Lindvior's Rapier Sealed x1; Aden Essence x6; Adena x1 000 000 000 |
| +2 Dragon Weapon - Rapier (Sealed) |  | Unlimited; No time limit |  | Valakas' Rapier Sealed x1; Fafurion's Rapier Sealed x1; Antharas' Rapier Sealed x1; Lindvior's Rapier Sealed x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Rapier Sealed x1; Fafurion's Rapier Sealed x1; Antharas' Rapier Sealed x1; Lindvior's Rapier Sealed x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Rapier Sealed x1; Fafurion's Rapier Sealed x1; Antharas' Rapier Sealed x1; Lindvior's Rapier Sealed x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Rapier Sealed x1; Fafurion's Rapier Sealed x1; Antharas' Rapier Sealed x1; Lindvior's Rapier Sealed x1; Aden Essence x6; Adena x1 000 000 000 |
| +3 Dragon Weapon - Rapier (Sealed) |  | Unlimited; No time limit |  | Valakas' Rapier Sealed x1; Fafurion's Rapier Sealed x1; Antharas' Rapier Sealed x1; Lindvior's Rapier Sealed x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Rapier Sealed x1; Fafurion's Rapier Sealed x1; Antharas' Rapier Sealed x1; Lindvior's Rapier Sealed x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Rapier Sealed x1; Fafurion's Rapier Sealed x1; Antharas' Rapier Sealed x1; Lindvior's Rapier Sealed x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Rapier Sealed x1; Fafurion's Rapier Sealed x1; Antharas' Rapier Sealed x1; Lindvior's Rapier Sealed x1; Aden Essence x6; Adena x1 000 000 000 |

- ⬜ Crafting costs differ by server
- ⬜ Essence

**Special**

| Product | Category | Limit | Result (item ID, chance, amount) | Crafting fee |
|---|---|---|---|---|
| Dragon Weapon - Magic Blunt Weapon | Weapons/ / armor Dragon weapon type | Unlimited; No time limit | Item 103882 25% x1; Item 103840 25% x1; Item 103854 25% x1; Item 103868 25% x1 | Valakas' Magic Blunt Weapon x1; Fafurion's Magic Blunt Weapon x1; Antharas' Magic Blunt Weapon x1; Lindvior's Magic Blunt Weapon x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Magic Blunt Weapon x1; Fafurion's Magic Blunt Weapon x1; Antharas' Magic Blunt Weapon x1; Lindvior's Magic Blunt Weapon x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Magic Blunt Weapon x1; Fafurion's Magic Blunt Weapon x1; Antharas' Magic Blunt Weapon x1; Lindvior's Magic Blunt Weapon x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Magic Blunt Weapon x1; Fafurion's Magic Blunt Weapon x1; Antharas' Magic Blunt Weapon x1; Lindvior's Magic Blunt Weapon x1; Aden Essence x6; Adena x7 000 000 000 |
| +1 Dragon Weapon - Magic Blunt Weapon | Weapons/ / armor Dragon weapon type | Unlimited; No time limit |  | Valakas' Magic Blunt Weapon x1; Fafurion's Magic Blunt Weapon x1; Antharas' Magic Blunt Weapon x1; Lindvior's Magic Blunt Weapon x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Magic Blunt Weapon x1; Fafurion's Magic Blunt Weapon x1; Antharas' Magic Blunt Weapon x1; Lindvior's Magic Blunt Weapon x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Magic Blunt Weapon x1; Fafurion's Magic Blunt Weapon x1; Antharas' Magic Blunt Weapon x1; Lindvior's Magic Blunt Weapon x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Magic Blunt Weapon x1; Fafurion's Magic Blunt Weapon x1; Antharas' Magic Blunt Weapon x1; Lindvior's Magic Blunt Weapon x1; Aden Essence x6; Adena x7 000 000 000 |
| +2 Dragon Weapon - Magic Blunt Weapon | Weapons/ / armor Dragon weapon type | Unlimited; No time limit |  | Valakas' Magic Blunt Weapon x1; Fafurion's Magic Blunt Weapon x1; Antharas' Magic Blunt Weapon x1; Lindvior's Magic Blunt Weapon x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Magic Blunt Weapon x1; Fafurion's Magic Blunt Weapon x1; Antharas' Magic Blunt Weapon x1; Lindvior's Magic Blunt Weapon x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Magic Blunt Weapon x1; Fafurion's Magic Blunt Weapon x1; Antharas' Magic Blunt Weapon x1; Lindvior's Magic Blunt Weapon x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Magic Blunt Weapon x1; Fafurion's Magic Blunt Weapon x1; Antharas' Magic Blunt Weapon x1; Lindvior's Magic Blunt Weapon x1; Aden Essence x6; Adena x7 000 000 000 |
| +3 Dragon Weapon - Magic Blunt Weapon | Weapons/ / armor Dragon weapon type | Unlimited; No time limit |  | Valakas' Magic Blunt Weapon x1; Fafurion's Magic Blunt Weapon x1; Antharas' Magic Blunt Weapon x1; Lindvior's Magic Blunt Weapon x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Magic Blunt Weapon x1; Fafurion's Magic Blunt Weapon x1; Antharas' Magic Blunt Weapon x1; Lindvior's Magic Blunt Weapon x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Magic Blunt Weapon x1; Fafurion's Magic Blunt Weapon x1; Antharas' Magic Blunt Weapon x1; Lindvior's Magic Blunt Weapon x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Magic Blunt Weapon x1; Fafurion's Magic Blunt Weapon x1; Antharas' Magic Blunt Weapon x1; Lindvior's Magic Blunt Weapon x1; Aden Essence x6; Adena x7 000 000 000 |
| Dragon Weapon - Magic Blunt Weapon (Sealed) | Weapons/ / armor Dragon weapon type | Unlimited; No time limit | Item 105372 25% x1; Item 105333 25% x1; Item 105346 25% x1; Item 105359 25% x1 | Valakas' Magic Blunt Weapon Sealed x1; Fafurion's Magic Blunt Weapon Sealed x1; Antharas' Magic Blunt Weapon Sealed x1; Lindvior's Magic Blunt Weapon Sealed x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Magic Blunt Weapon Sealed x1; Fafurion's Magic Blunt Weapon Sealed x1; Antharas' Magic Blunt Weapon Sealed x1; Lindvior's Magic Blunt Weapon Sealed x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Magic Blunt Weapon Sealed x1; Fafurion's Magic Blunt Weapon Sealed x1; Antharas' Magic Blunt Weapon Sealed x1; Lindvior's Magic Blunt Weapon Sealed x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Magic Blunt Weapon Sealed x1; Fafurion's Magic Blunt Weapon Sealed x1; Antharas' Magic Blunt Weapon Sealed x1; Lindvior's Magic Blunt Weapon Sealed x1; Aden Essence x6; Adena x7 000 000 000 |
| +1 Dragon Weapon - Magic Blunt Weapon (Sealed) | Weapons/ / armor Dragon weapon type | Unlimited; No time limit |  | Valakas' Magic Blunt Weapon Sealed x1; Fafurion's Magic Blunt Weapon Sealed x1; Antharas' Magic Blunt Weapon Sealed x1; Lindvior's Magic Blunt Weapon Sealed x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Magic Blunt Weapon Sealed x1; Fafurion's Magic Blunt Weapon Sealed x1; Antharas' Magic Blunt Weapon Sealed x1; Lindvior's Magic Blunt Weapon Sealed x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Magic Blunt Weapon Sealed x1; Fafurion's Magic Blunt Weapon Sealed x1; Antharas' Magic Blunt Weapon Sealed x1; Lindvior's Magic Blunt Weapon Sealed x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Magic Blunt Weapon Sealed x1; Fafurion's Magic Blunt Weapon Sealed x1; Antharas' Magic Blunt Weapon Sealed x1; Lindvior's Magic Blunt Weapon Sealed x1; Aden Essence x6; Adena x7 000 000 000 |
| +2 Dragon Weapon - Magic Blunt Weapon (Sealed) | Weapons/ / armor Dragon weapon type | Unlimited; No time limit |  | Valakas' Magic Blunt Weapon Sealed x1; Fafurion's Magic Blunt Weapon Sealed x1; Antharas' Magic Blunt Weapon Sealed x1; Lindvior's Magic Blunt Weapon Sealed x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Magic Blunt Weapon Sealed x1; Fafurion's Magic Blunt Weapon Sealed x1; Antharas' Magic Blunt Weapon Sealed x1; Lindvior's Magic Blunt Weapon Sealed x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Magic Blunt Weapon Sealed x1; Fafurion's Magic Blunt Weapon Sealed x1; Antharas' Magic Blunt Weapon Sealed x1; Lindvior's Magic Blunt Weapon Sealed x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Magic Blunt Weapon Sealed x1; Fafurion's Magic Blunt Weapon Sealed x1; Antharas' Magic Blunt Weapon Sealed x1; Lindvior's Magic Blunt Weapon Sealed x1; Aden Essence x6; Adena x7 000 000 000 |
| +3 Dragon Weapon - Magic Blunt Weapon (Sealed) | Weapons/ / armor Dragon weapon type | Unlimited; No time limit |  | Valakas' Magic Blunt Weapon Sealed x1; Fafurion's Magic Blunt Weapon Sealed x1; Antharas' Magic Blunt Weapon Sealed x1; Lindvior's Magic Blunt Weapon Sealed x1; Aden Essence x3; Adena x1 200 000 000; +1 Valakas' Magic Blunt Weapon Sealed x1; Fafurion's Magic Blunt Weapon Sealed x1; Antharas' Magic Blunt Weapon Sealed x1; Lindvior's Magic Blunt Weapon Sealed x1; Aden Essence x4; Adena x3 000 000 000; +2 Valakas' Magic Blunt Weapon Sealed x1; Fafurion's Magic Blunt Weapon Sealed x1; Antharas' Magic Blunt Weapon Sealed x1; Lindvior's Magic Blunt Weapon Sealed x1; Aden Essence x5; Adena x5 000 000 000; +3 Valakas' Magic Blunt Weapon Sealed x1; Fafurion's Magic Blunt Weapon Sealed x1; Antharas' Magic Blunt Weapon Sealed x1; Lindvior's Magic Blunt Weapon Sealed x1; Aden Essence x6; Adena x7 000 000 000 |
| Product | Category | Limit | Result (item ID, chance, amount) | Crafting fee |
|---|---|---|---|---|
| Dragon Weapon - Magic Blunt Weapon |  | Unlimited; No time limit | Item 103882 25% x1; Item 103840 25% x1; Item 103854 25% x1; Item 103868 25% x1 | Valakas' Magic Blunt Weapon x1; Fafurion's Magic Blunt Weapon x1; Antharas' Magic Blunt Weapon x1; Lindvior's Magic Blunt Weapon x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Magic Blunt Weapon x1; Fafurion's Magic Blunt Weapon x1; Antharas' Magic Blunt Weapon x1; Lindvior's Magic Blunt Weapon x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Magic Blunt Weapon x1; Fafurion's Magic Blunt Weapon x1; Antharas' Magic Blunt Weapon x1; Lindvior's Magic Blunt Weapon x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Magic Blunt Weapon x1; Fafurion's Magic Blunt Weapon x1; Antharas' Magic Blunt Weapon x1; Lindvior's Magic Blunt Weapon x1; Aden Essence x6; Adena x1 000 000 000 |
| +1 Dragon Weapon - Magic Blunt Weapon |  | Unlimited; No time limit |  | Valakas' Magic Blunt Weapon x1; Fafurion's Magic Blunt Weapon x1; Antharas' Magic Blunt Weapon x1; Lindvior's Magic Blunt Weapon x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Magic Blunt Weapon x1; Fafurion's Magic Blunt Weapon x1; Antharas' Magic Blunt Weapon x1; Lindvior's Magic Blunt Weapon x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Magic Blunt Weapon x1; Fafurion's Magic Blunt Weapon x1; Antharas' Magic Blunt Weapon x1; Lindvior's Magic Blunt Weapon x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Magic Blunt Weapon x1; Fafurion's Magic Blunt Weapon x1; Antharas' Magic Blunt Weapon x1; Lindvior's Magic Blunt Weapon x1; Aden Essence x6; Adena x1 000 000 000 |
| +2 Dragon Weapon - Magic Blunt Weapon |  | Unlimited; No time limit |  | Valakas' Magic Blunt Weapon x1; Fafurion's Magic Blunt Weapon x1; Antharas' Magic Blunt Weapon x1; Lindvior's Magic Blunt Weapon x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Magic Blunt Weapon x1; Fafurion's Magic Blunt Weapon x1; Antharas' Magic Blunt Weapon x1; Lindvior's Magic Blunt Weapon x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Magic Blunt Weapon x1; Fafurion's Magic Blunt Weapon x1; Antharas' Magic Blunt Weapon x1; Lindvior's Magic Blunt Weapon x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Magic Blunt Weapon x1; Fafurion's Magic Blunt Weapon x1; Antharas' Magic Blunt Weapon x1; Lindvior's Magic Blunt Weapon x1; Aden Essence x6; Adena x1 000 000 000 |
| +3 Dragon Weapon - Magic Blunt Weapon |  | Unlimited; No time limit |  | Valakas' Magic Blunt Weapon x1; Fafurion's Magic Blunt Weapon x1; Antharas' Magic Blunt Weapon x1; Lindvior's Magic Blunt Weapon x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Magic Blunt Weapon x1; Fafurion's Magic Blunt Weapon x1; Antharas' Magic Blunt Weapon x1; Lindvior's Magic Blunt Weapon x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Magic Blunt Weapon x1; Fafurion's Magic Blunt Weapon x1; Antharas' Magic Blunt Weapon x1; Lindvior's Magic Blunt Weapon x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Magic Blunt Weapon x1; Fafurion's Magic Blunt Weapon x1; Antharas' Magic Blunt Weapon x1; Lindvior's Magic Blunt Weapon x1; Aden Essence x6; Adena x1 000 000 000 |
| Dragon Weapon - Magic Blunt Weapon (Sealed) |  | Unlimited; No time limit | Item 105372 25% x1; Item 105333 25% x1; Item 105346 25% x1; Item 105359 25% x1 | Valakas' Magic Blunt Weapon Sealed x1; Fafurion's Magic Blunt Weapon Sealed x1; Antharas' Magic Blunt Weapon Sealed x1; Lindvior's Magic Blunt Weapon Sealed x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Magic Blunt Weapon Sealed x1; Fafurion's Magic Blunt Weapon Sealed x1; Antharas' Magic Blunt Weapon Sealed x1; Lindvior's Magic Blunt Weapon Sealed x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Magic Blunt Weapon Sealed x1; Fafurion's Magic Blunt Weapon Sealed x1; Antharas' Magic Blunt Weapon Sealed x1; Lindvior's Magic Blunt Weapon Sealed x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Magic Blunt Weapon Sealed x1; Fafurion's Magic Blunt Weapon Sealed x1; Antharas' Magic Blunt Weapon Sealed x1; Lindvior's Magic Blunt Weapon Sealed x1; Aden Essence x6; Adena x1 000 000 000 |
| +1 Dragon Weapon - Magic Blunt Weapon (Sealed) |  | Unlimited; No time limit |  | Valakas' Magic Blunt Weapon Sealed x1; Fafurion's Magic Blunt Weapon Sealed x1; Antharas' Magic Blunt Weapon Sealed x1; Lindvior's Magic Blunt Weapon Sealed x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Magic Blunt Weapon Sealed x1; Fafurion's Magic Blunt Weapon Sealed x1; Antharas' Magic Blunt Weapon Sealed x1; Lindvior's Magic Blunt Weapon Sealed x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Magic Blunt Weapon Sealed x1; Fafurion's Magic Blunt Weapon Sealed x1; Antharas' Magic Blunt Weapon Sealed x1; Lindvior's Magic Blunt Weapon Sealed x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Magic Blunt Weapon Sealed x1; Fafurion's Magic Blunt Weapon Sealed x1; Antharas' Magic Blunt Weapon Sealed x1; Lindvior's Magic Blunt Weapon Sealed x1; Aden Essence x6; Adena x1 000 000 000 |
| +2 Dragon Weapon - Magic Blunt Weapon (Sealed) |  | Unlimited; No time limit |  | Valakas' Magic Blunt Weapon Sealed x1; Fafurion's Magic Blunt Weapon Sealed x1; Antharas' Magic Blunt Weapon Sealed x1; Lindvior's Magic Blunt Weapon Sealed x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Magic Blunt Weapon Sealed x1; Fafurion's Magic Blunt Weapon Sealed x1; Antharas' Magic Blunt Weapon Sealed x1; Lindvior's Magic Blunt Weapon Sealed x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Magic Blunt Weapon Sealed x1; Fafurion's Magic Blunt Weapon Sealed x1; Antharas' Magic Blunt Weapon Sealed x1; Lindvior's Magic Blunt Weapon Sealed x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Magic Blunt Weapon Sealed x1; Fafurion's Magic Blunt Weapon Sealed x1; Antharas' Magic Blunt Weapon Sealed x1; Lindvior's Magic Blunt Weapon Sealed x1; Aden Essence x6; Adena x1 000 000 000 |
| +3 Dragon Weapon - Magic Blunt Weapon (Sealed) |  | Unlimited; No time limit |  | Valakas' Magic Blunt Weapon Sealed x1; Fafurion's Magic Blunt Weapon Sealed x1; Antharas' Magic Blunt Weapon Sealed x1; Lindvior's Magic Blunt Weapon Sealed x1; Aden Essence x3; Adena x160 000 000; +1 Valakas' Magic Blunt Weapon Sealed x1; Fafurion's Magic Blunt Weapon Sealed x1; Antharas' Magic Blunt Weapon Sealed x1; Lindvior's Magic Blunt Weapon Sealed x1; Aden Essence x4; Adena x400 000 000; +2 Valakas' Magic Blunt Weapon Sealed x1; Fafurion's Magic Blunt Weapon Sealed x1; Antharas' Magic Blunt Weapon Sealed x1; Lindvior's Magic Blunt Weapon Sealed x1; Aden Essence x5; Adena x700 000 000; +3 Valakas' Magic Blunt Weapon Sealed x1; Fafurion's Magic Blunt Weapon Sealed x1; Antharas' Magic Blunt Weapon Sealed x1; Lindvior's Magic Blunt Weapon Sealed x1; Aden Essence x6; Adena x1 000 000 000 |

### Sieges

- ⬜ The Giran Siege preliminary round has begun

| Siege Schedule | Thursdays, Fridays and Saturdays at 21:00 |
|---|---|
| Siege Preparation | Applications open at 21:00.; Entry begins at 21:05. |
| Siege Participants | 50 vs. 50 battle |

- ⬜ The following NPCs are located in the entry areas: Lionel Hunter and Herphah
- ⬜ All players receive the Seal of Ruler
- ⬜ When the siege begins, each participant receives the Lionel Hunter and Herpha buffs. While these effects are active, all buffs and debuffs remain after death
- ⬜ The Outer Gate can be used to move to the Sacred Artifact of Giran. Target the Sacred Artifact of Giran to use Ruler's Seal
- ⬜ When the Sacred Artifact of Giran is successfully sealed, the artifact changes to the color of the team that captured it and all members of the opposing team are moved to the entry area
- ⬜ After the Sacred Artifact of Giran is successfully sealed, it cannot be targeted for 15 seconds
- ⬜ When the seal succeeds, the opposing team's Castle Wall is destroyed
- ⬜ The interface shows the current stage, remaining time and each team's score
- ⬜ The scoring rules below apply while the Giran Holy Artifact is under a team's control

| Battle Time | Level | Points every 3 sec. |
|---|---|---|
| 0-10 min. | I | 1 point |
| 10-20 min. | II | 2 points |
| 20-30 min. | III | 6 points |
| | Blessing | 15 points |

- ⬜ If one team controls the Sacred Artifact of Giran and the opposing team does not attempt to apply its seal for 2 minutes, the Blessing of the Sacred Artifact of Giran is activated and members of the opposing team receive a warning in a private message
- ⬜ The siege ends when one team reaches 1,000 or more points or when the allotted time expires
- ⬜ The winner is either the first team to reach 1,000 points or, if time expires, the team with the higher score
- ⬜ If both teams have the same score, all participants receive consolation rewards

### End of the Previous Siege System

- ⬜ Sieges previously held on Essence servers have been removed

| Removed Content |
|---|
| World Siege |
| Giran Siege |
| Giran Relic Defense |

- ⬜ Giran and Aden Castle taxes accumulated in the treasury before the update will be transferred to the Clan Leaders

### Compounding

- ⬜ Compounding 2 +10 Spirit Agathion Coupons (Time-limited) [Sealed] has a certain chance to produce a Spirit King Agathion Chest (Time-limited) [Sealed]

| Compounding Result | Required Materials |
|---|---|
| Spirit King Agathion Chest (Time-limited) `[Sealed]` x1; OR; +10 Spirit Agathion Coupon (Time-limited) `[Sealed]` x1 | +10 Spirit Agathion Coupon (Time-limited) `[Sealed]` x2; 50,000,000 Adena |

- ⬜ Opening a Spirit King Agathion Chest (Time-limited) [Sealed] grants one of the following items with a certain chance:

| Obtained with a Certain Chance |  |
|---|---|
| Ignis, King of Fire Spirits `[Sealed]` | Ignis, King of Fire Spirits `[Sealed]` |
| Nebula, Queen of Water Spirits `[Sealed]` x1 | Procella, King of Wind Spirits `[Sealed]` x1 |
| Petram, King of Earth Spirits `[Sealed]` x1 | Light Spirit King Rumiel `[Sealed]` x1 |

### Clan

- ⬜ When characters, including pets and servitors, join the same Party or Command Channel as members of a hostile Clan, they temporarily become enemies
- ⬜ Temporary hostility applies the same status as regular Clan hostility
- ⬜ If a Party/Command Channel contains members of hostile Clans, a one-sword/two-sword marker identifying the hostile Clan is displayed
- ⬜ When characters form a Party/Command Channel with a hostile Clan, using the Attack action deals the strike immediately

### Fortress Battle

- ⬜ With the addition of Cross-Server War, Fortress Battles are no longer held on Sundays
- ⬜ Fortress Battles continue as usual on all other days

### Item Removal

- ⬜ Items

## Other Changes

- ⬜ World Zone: fixed an issue where PvP was unavailable in the Pagan Temple hunting zone
- ⬜ Fixed an issue where the world boss Andreas van Halter did not use the Air Bind skill
- ⬜ Heroic and Legendary buffs no longer disappear when certain other buffs are applied
- ⬜ Affected skills: Phoenix Shield, Legendary Archer, Shelter, Serenity, Excessive Charge, Touch of Pa'agrio
- ⬜ Fixed an issue where the line Knockdown Resistance was missing from the Antharas Doll description
- ⬜ Fixed an issue where Combat Power did not work correctly for Aquamarine, Emerald and Sapphire
- ⬜ Fixed an issue where the 2,000 SP Scroll [Sealed] could not be used
- ⬜ Fixed an issue where bow attacks did not consume arrows
- ✅ Fixed an issue where the visual effect of Dragon Strike was sometimes not displayed depending on the terrain and camera angle *(client)*
- ⬜ Fixed an issue where characters forcibly moved to the Underground Labyrinth due to PK penalties could use Free Teleport to leave the Underground Labyrinth
- ⬜ Notifications about special item drops now appear not only after defeating bosses, but also after defeating monsters
- ⬜ Fixed an issue where the Pattern interface on Eva server did not display the effects of using STR/CON/DEX/INT/MEN/WIT Dyes [Sealed]
- ⬜ Fixed an issue where Secret Mafia Hideout sometimes did not grant rewards for attacking Luciano or landing the final blow
- ⬜ Clan Leaders no longer receive the following skills based on Clan Level: Build Headquarters and Seal of Ruler
- ⬜ In the Purified Immortal Spheres description, inaccuracies concerning the use of Dragon Weapons have been corrected
- ⬜ Fixed an issue where the Dolls window sometimes opened with a delay
- ⬜ Fixed an issue with teleporting from Crow Village to Horon's Bamboo Forest
- ⬜ Fixed an issue where the lowest-level Dragon Rune was granted during Dragon raids regardless of the runes owned
- ⬜ Fixed an issue where the DEX increase from the enchantment effect of +8 or higher Protection Leather Armor was applied incorrectly. The +8 or higher enchantment effects have been changed as follows: +8 Protection Leather Armor: DEX +3 to +4, +9 Protection Leather Armor: DEX +4 to +5, +10 Protection Leather Armor: DEX +5 to +6
- ⬜ Fixed an issue where the description of the Agathion Bracelet for Fire Spirit King Ignis referred to an AoE Damage Bonus instead of an AoE Skill Damage Bonus
- ⬜ Fixed an issue where the material acquisition method displayed in the skill learning window applied only to Essence servers
- ⬜ Fixed an issue where the quest Stop the Sel Mahum Gathering 5, intended for Lv. 88 and higher characters in Sel Mahum Camp, could not be completed
- ⬜ Fixed an issue where the Reset button was available in the item enchantment window even when no item was selected
- ⬜ Cooldown information has been added to the Stigma effect description for Dragon Weapon active skills
- ⬜ Fixed an issue where the Weapon Appearance - Sorrowful Sword could not be unlocked for one-handed swords because the item was sealed
- ⬜ Adjusted damage calculation when effects that reduce received skill damage are applied to attacks that hit 2 or more times
- ⬜ Fixed an issue where Clan War was active in the Secret Mafia Hideout hunting zone
- ⬜ Information about how to obtain the corresponding items has been added to the Item Conversion interface
- ⬜ Sealed items have been added to the Sorrowful Sword weapon appearance material list in the Jewelry section
- ⬜ Defeating a titled monster in the target hunting zones now has a certain chance to spawn a Phantom Mask monster

| Hunting Zones |
|---|
| Fire Dragon Swamp, Aden Royal Cemetery, Wind Forest, Water Dragon Canyon, Fafurion Temple Entrance, Horon's Bamboo Forest |

- ⬜ Lv. 80 Raid Bosses have been changed to Lv. 85
- ⬜ Fixed an issue where the Knockdown effect was displayed in the buff bar when using Knockdown skills linked to Valakas/Fafurion/Lindvior/Antharas Weapons
- ⬜ Affected skills: Flame Stigma, Water Barrage, Air Current, Crusher
- ⬜ Fixed an issue where the Clan Return Prohibition effect could be removed by other skills with similar effects
- ⬜ Fixed an issue where the Guardian Contract obtained from the Mystical Surprise Chest did not work correctly
- ⬜ The chest contents have not changed. Only the Contract's state has changed: it is now sealed
- ⬜ The bosses Deraka and Amad, which appear during the Orc Fortress Battle, are no longer affected by anomalies
- ⬜ The category for products crafted using Doll Summon Coupons - 1 Time and Adena has been changed to <Enhancement/Growth>
- ⬜ Products in Special Crafting to Events and Promotions have been divided into smaller groups and moved to their corresponding content sections
- ⬜ Fixed an issue where the radar could not be zoomed in or out in towns
- ✅ Improved the icon display for broken weapons and armor *(client)*
- ⬜ Forest of Mirrors has been removed from the teleport list
- ✅ When a Legion Cloak is equipped by a Samurai, Assassin, High Elf, Death Knight or Sylph, a special visual effect is applied *(client)*
- ✅ The <Attention!> section of the Class Change Coupon (Time-limited) [Sealed] tooltip has been expanded with information about skill resets *(client)*
- ⬜ Learned skills are not deleted as they are during a paid reset: skills from the previous class are retained and can be used immediately after changing back to that class
- ⬜ Fixed an issue where the Contacts window could not be used to invite friends to the Clan
- ⬜ Fixed an issue where an incorrect message appeared when a friend connected or disconnected
- ⬜ Horon's Bamboo Forest now has two teleport destinations: Horon's Bamboo Forest and Horon's Bamboo Forest Thicket. They correspond to different hunting zone difficulty levels
- ✅ A Kamael ranking effect has been added to the visual effects of ranking cloaks (Celestial Cloak and Legion Cloak) *(client)*
- ⬜ Fixed an issue where the world map was displayed incorrectly upon entering Ancient Ruins (Dragon Valley)
- ⬜ Information about a nonexistent effect has been removed from the Furious Sword Heart skill description
- ⬜ Missing information about the number of attacks has been added to the Walk in Monster Woods skill description
- ⬜ Fixed an issue where the Snow Avalanche - True Slaughter skill description did not list the required item (Spirit Ore)
- ⬜ Fixed an issue with loot rights for Giran Harbor Raid Bosses on Eva server
- ⬜ Any raid participant could obtain loot rights regardless of their contribution to the victory
- ⬜ Fixed an issue where the Doll acquisition message was sometimes not displayed if a successful point-award message appeared at the same time after using an Elixir
- ⬜ The Battle with the Dark Legion has ended
- ⬜ For convenience, the repeat Party Matching notification interval has been changed to 1 min. 30 sec.
- ⬜ Extracting a Legendary skill now requires Aden's Blessing Sealed x3
- ⬜ During the Break the Chains promo, a 50% discount is applied to extracting Rare skill enchantments
