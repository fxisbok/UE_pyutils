# thirdparty
import unreal

# inhouse
import custom_menu_data
import register_menu

import on_started_unreal

import texture_actions
import material_actions
import general_actions


# MENU_DATA = custom_menu_data.ASSET_MENU_DATA

unreal.log("Automatic Python Tool Registration...")
register_menu.ASSET_CONTEXT().register_asset_context_menu_batch(
    custom_menu_data.ASSET_MENU_DATA
)
register_menu.DEFAULT_CONTEXT().register_context_menu_batch(
    custom_menu_data.DEFAULT_MENU_DATA
)

# startup callback commands (execute unreal native command)
on_started_unreal.run_unreal_commands("culture=en")
