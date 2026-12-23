from dataclasses import dataclass
from Options import (
    StartInventoryPool, PerGameCommonOptions, DefaultOnToggle, Range, Toggle, DeathLink, Choice, Visibility
)


class TrackSwitches(Choice):
    """
    Randomize the track switches.

    **No:** Disabled.

    **Once:** When a switch is received, enable all the track switches.

    **All:** The 7 track switches are randomized.
    """
    display_name = "Track switches"
    option_no = 0
    option_once = 1
    option_all = 2
    default = 2
    visibility = Visibility.all


class CursedFogs(Choice):
    """
    Add non-interaction zones called 'Cursed Fogs' to several open regions.
    34 out of 43 regions will be cursed.
    You must obtain randomized 'Fogbane Relics' to clear the fogs.
    This option is designed to add more Spheres (it does not exist in the base game).

    **No:** Disabled.

    **Once:** When a Fogbane Relic is received, clear all the Cursed Fogs.

    **All:** One Fogbane Relic clears one Cursed Fog (34 relics for 34 regions).
    """
    display_name = "Cursed Fogs"
    option_no = 0
    option_once = 1
    option_all = 2
    default = 2
    visibility = Visibility.all


class SpeedUpgrade(Choice):
    """
    The speed upgrade of the train must be unlocked or speed levels must be received.

    **No:** Disabled.

    **Unlock:** The speed upgrade is locked until it is received (still needs scraps to upgrade).

    **Levels:** The speed upgrade is disabled, it freely upgrades when a speed level is received (9 in total).
    """
    display_name = "Speed Upgrade"
    option_no = 0
    option_unlock = 1
    option_levels = 2
    default = 0
    visibility = Visibility.all


class DamageUpgrade(Choice):
    """
    The damage upgrade of the train must be unlocked or damage levels must be received.

    **No:** Disabled.

    **Unlock:** The damage upgrade is locked until it is received (still needs scraps to upgrade).

    **Levels:** The damage upgrade is disabled, it freely upgrades when a damage level is received (9 in total).
    """
    display_name = "Damage Upgrade"
    option_no = 0
    option_unlock = 1
    option_levels = 2
    default = 0
    visibility = Visibility.all


class ArmorUpgrade(Choice):
    """
    The armor upgrade of the train must be unlocked or armor levels must be received.

    **No:** Disabled.

    **Unlock:** The armor upgrade is locked until it is received (still needs scraps to upgrade).

    **Levels:** The armor upgrade is disabled, it freely upgrades when an armor level is received (9 in total).
    """
    display_name = "Armor Upgrade"
    option_no = 0
    option_unlock = 1
    option_levels = 2
    default = 0
    visibility = Visibility.all


class StartingGun(Choice):
    """
    Set the starting gun among the 4 possible guns.
    """
    display_name = "Starting gun"
    option_derailer = 0
    option_bug_spray = 1
    option_the_boomer = 2
    option_bob = 3
    default = 0
    visibility = Visibility.all


class YellowPaintCanRule(Choice):
    """
    Add a randomization rule for the Yellow Paint Can.

    **No:** Disabled.

    **Randomized:** Randomize the Paint Can.

    **Backward:** Randomize the Paint Can and lock the Backward lever until the Paint Can is received.
    """
    display_name = "Yellow Paint Can rule"
    option_no = 0
    option_randomized = 1
    option_backward = 2
    default = 1
    visibility = Visibility.all


class OrangePaintCanRule(Choice):
    """
    Add a randomization rule for the Orange Paint Can.

    **No:** Disabled.

    **Randomized:** Randomize the Paint Can.

    **Sprint:** Randomize the Paint Can and lock the Sprint ability until the Paint Can is received.
    """
    display_name = "Orange Paint Can rule"
    option_no = 0
    option_randomized = 1
    option_sprint = 2
    default = 1
    visibility = Visibility.all


class RedPaintCanRule(Choice):
    """
    Add a randomization rule for the Red Paint Can.

    **No:** Disabled.

    **Randomized:** Randomize the Paint Can.

    **Fall:** Randomize the Paint Can and any fall damage causes a death until the Paint Can is received.

    **OHKO:** Randomize the Paint Can and any damage causes a death (One Hit Knock-Out) until the Paint Can is received.
    """
    display_name = "Red Paint Can rule"
    option_no = 0
    option_randomized = 1
    option_fall = 2
    option_ohko = 3
    default = 1
    visibility = Visibility.all


class PinkPaintCanRule(Choice):
    """
    Add a randomization rule for the Pink Paint Can.

    **No:** Disabled.

    **Randomized:** Randomize the Paint Can.

    **Jump:** Randomize the Paint Can and lock the Jump ability until the Paint Can is received.
    """
    display_name = "Pink Paint Can rule"
    option_no = 0
    option_randomized = 1
    option_jump = 2
    default = 1
    visibility = Visibility.all


class PurplePaintCanRule(Choice):
    """
    Add a randomization rule for the Purple Paint Can.

    **No:** Disabled.

    **Randomized:** Randomize the Paint Can.

    **Shoot:** Randomize the Paint Can and lock the gunning platform until the Paint Can is received.
    """
    display_name = "Purple Paint Can rule"
    option_no = 0
    option_randomized = 1
    option_shoot = 2
    default = 1
    visibility = Visibility.all


class BluePaintCanRule(Choice):
    """
    Add a randomization rule for the Blue Paint Can.

    **No:** Disabled.

    **Randomized:** Randomize the Paint Can.

    **Swim:** Randomize the Paint Can and lock the Swim ability until the Paint Can is received.
    """
    display_name = "Blue Paint Can rule"
    option_no = 0
    option_randomized = 1
    option_swim = 2
    default = 1
    visibility = Visibility.all


class TealPaintCanRule(Choice):
    """
    Add a randomization rule for the Teal Paint Can.

    **No:** Disabled.

    **Randomized:** Randomize the Paint Can.

    **Talk:** Randomize the Paint Can and lock the Talk ability (nobody will answer) until the Paint Can is received.
    """
    display_name = "Teal Paint Can rule"
    option_no = 0
    option_randomized = 1
    option_talk = 2
    default = 1
    visibility = Visibility.all


class GreenPaintCanRule(Choice):
    """
    Add a randomization rule for the Green Paint Can.

    **No:** Disabled.

    **Randomized:** Randomize the Paint Can.

    **Forward:** Randomize the Paint Can and lock the Forward lever until the Paint Can is received.
    """
    display_name = "Green Paint Can rule"
    option_no = 0
    option_randomized = 1
    option_forward = 2
    default = 1
    visibility = Visibility.all


class LimePaintCanRule(Choice):
    """
    Add a randomization rule for the Lime Paint Can.

    **No:** Disabled.

    **Randomized:** Randomize the Paint Can.

    **Hear:** Randomize the Paint Can and lock the Hear ability (attacks will be quiet) until the Paint Can is received.
    """
    display_name = "Lime Paint Can rule"
    option_no = 0
    option_randomized = 1
    option_hear = 2
    default = 1
    visibility = Visibility.all


class WhitePaintCanRule(Choice):
    """
    Add a randomization rule for the White Paint Can.

    **No:** Disabled.

    **Randomized:** Randomize the Paint Can.

    **Read:** Randomize the Paint Can and lock the Read ability (illegible Notes) until the Paint Can is received.
    """
    display_name = "White Paint Can rule"
    option_no = 0
    option_randomized = 1
    option_read = 2
    default = 1
    visibility = Visibility.all


class GrayPaintCanRule(Choice):
    """
    Add a randomization rule for the Gray Paint Can.

    **No:** Disabled.

    **Randomized:** Randomize the Paint Can.

    **Lean:** Randomize the Paint Can and lock the Lean ability until the Paint Can is received.
    """
    display_name = "Gray Paint Can rule"
    option_no = 0
    option_randomized = 1
    option_lean = 2
    default = 1
    visibility = Visibility.all


class BlackPaintCanRule(Choice):
    """
    Add a randomization rule for the Black Paint Can.

    **No:** Disabled.

    **Randomized:** Randomize the Paint Can.

    **Teleport:** Randomize the Paint Can and lock the Teleport ability until the Paint Can is received.
    This not native feature allows to be teleported to the train after a channeling period by pressing a dedicated key.
    """
    display_name = "Black Paint Can rule"
    option_no = 0
    option_randomized = 1
    option_teleport = 2
    default = 1
    visibility = Visibility.all


@dataclass
class CCCharlesOptions(PerGameCommonOptions):
    start_inventory_from_pool: StartInventoryPool
    track_switches: TrackSwitches
    cursed_fogs: CursedFogs
    speed_upgrade: SpeedUpgrade
    damage_upgrade: DamageUpgrade
    armor_upgrade: ArmorUpgrade
    starting_gun: StartingGun
    yellow_paint_can_rule: YellowPaintCanRule
    orange_paint_can_rule: OrangePaintCanRule
    red_paint_can_rule: RedPaintCanRule
    pink_paint_can_rule: PinkPaintCanRule
    purple_paint_can_rule: PurplePaintCanRule
    blue_paint_can_rule: BluePaintCanRule
    teal_paint_can_rule: TealPaintCanRule
    green_paint_can_rule: GreenPaintCanRule
    lime_paint_can_rule: LimePaintCanRule
    white_paint_can_rule: WhitePaintCanRule
    gray_paint_can_rule: GrayPaintCanRule
    black_paint_can_rule: BlackPaintCanRule
    death_link: DeathLink
