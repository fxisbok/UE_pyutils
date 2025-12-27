# TEMPLATE_DATA = {
#     "menu_name1": {
#         "submenu_name1": {
#             "tooltip": "basic tooltip",
#             "cmd": "unreal.log('hello world!')"
#         },
#         "submenu_name2": {
#             "tooltip": "basic tooltip",
#             "cmd": "unreal.log('hello world!')"
#         },
#     },
#     "menu_name2": {
#         "submenu_name3": {
#             "tooltip": "basic tooltip",
#             "cmd": "unreal.log('hello world!')"
#         },
#         "submenu_name4": {
#             "tooltip": "basic tooltip",
#             "cmd": "unreal.log('hello world!')"
#         },
#     },
# }
import material_actions
import general_actions



ASSET_MENU_DATA = {
    "General Actions": {
        "Backup Selected Assets": {
            "tooltip": "copy selected assets below backups folder",
            "cmd": "general_actions.backup_selected_assets()"
        },
    },
    "Texture Actions": {
        "Set Compress Type (BC7)": {
            "tooltip": "change selected texture asset compress type to BC7",
            "cmd": "texture_actions.set_selected_textures_to_bc7()"
        },
        "Set Tiling Clamp (Both)": {
            "tooltip": "basic tooltip",
            "cmd": "texture_actions.set_tiling_method(True, True)"
        },
        "Set Tiling Clamp (X)": {
            "tooltip": "basic tooltip",
            "cmd": "texture_actions.set_tiling_method(True, False)"
        },
        "Set Tiling Clamp (Y)": {
            "tooltip": "basic tooltip",
            "cmd": "texture_actions.set_tiling_method(False, True)"
        },
        "Set Tiling Wrap (Both)": {
            "tooltip": "basic tooltip",
            "cmd": "texture_actions.set_tiling_method(False, False)"
        },
    },
    "Test Actions": {
        "submenu_name3": {
            "tooltip": "basic tooltip",
            "cmd": "unreal.log('hello world!')"
        },
        "submenu_name4": {
            "tooltip": "basic tooltip",
            "cmd": "unreal.log('hello world!')"
        },
    },
}

DEFAULT_MENU_DATA = {
    "Material Actions": {
        "Register MasterMaterials": {
            "tooltip": "register master material actions",
            "cmd": "material_actions.register_master_material_menu()"
        },
    },
    "Test Actions": {
        "submenu_name3": {
            "tooltip": "basic tooltip",
            "cmd": "unreal.log('hello world!')"
        },
        "submenu_name4": {
            "tooltip": "basic tooltip",
            "cmd": "unreal.log('hello world!')"
        },
    },
}
