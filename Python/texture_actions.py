import unreal


class CONST:
    LOG_PREFIX = ":: TEXTURE ACTION ::"

def set_selected_textures_to_bc7() -> None:
    selected_assets = unreal.EditorUtilityLibrary.get_selected_assets()
    if not selected_assets: return

    unreal.log(f"{CONST.LOG_PREFIX} Change {len(selected_assets)} Assets to BC7")

    for tex_asset in selected_assets:
        if not isinstance(tex_asset, unreal.Texture): continue
        current_setting = tex_asset.get_editor_property('compression_settings')
        if current_setting == unreal.TextureCompressionSettings.TC_BC7: continue

        tex_asset.set_editor_property(
            'compression_settings',
            unreal.TextureCompressionSettings.TC_BC7
        )
        unreal.log(f"{CONST.LOG_PREFIX} {tex_asset.get_name()} changed to BC7")
    unreal.log(f"{CONST.LOG_PREFIX} JOB COMPLETE")


def set_tiling_method(U_mode: bool, V_mode: bool) -> None:
    selected_assets = unreal.EditorUtilityLibrary.get_selected_assets()

    if not selected_assets: return
    CLAMP_MODE = unreal.TextureAddress.TA_CLAMP
    WRAP_MODE = unreal.TextureAddress.TA_WRAP

    for asset in selected_assets:
        if not isinstance(asset, unreal.Texture): continue
        if U_mode:
            asset.set_editor_property('address_x', CLAMP_MODE)
        else:
            asset.set_editor_property('address_x', WRAP_MODE)
        if V_mode:
            asset.set_editor_property('address_y', CLAMP_MODE)
        else:
            asset.set_editor_property('address_y', WRAP_MODE)
