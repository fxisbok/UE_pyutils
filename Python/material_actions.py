import os
import time
import hashlib
import unreal


class CONST:
    MM_PATH = "/Game/MAT/MM"
    MM_PREFIX = "MM_"
    SECTION_NAME = "MatMenu"
    LOG_PREFIX = ":: MATERIAL ACTION ::"


def get_random_short_id(length: int = 5) -> str:
    seed = str(time.time())
    hash_val = hashlib.md5(seed.encode()).hexdigest()
    return hash_val[:length].upper()

def get_mm_from_folder(s_path: str) -> list:
    asset_registry = unreal.AssetRegistryHelpers.get_asset_registry()
    assets = asset_registry.get_assets_by_path(
        s_path,
        # recursive=True
    )
    # {package_name: "/Game/MAT/MM/MM_sprite_v04", package_path: "/Game/MAT/MM", asset_name: "MM_sprite_v04",
    #  asset_class_path: {package_name: "/Script/Engine", asset_name: "Material"}},
    master_materials = list()
    for asset in assets:
        # print(asset.asset_name, dir(asset.asset_name))
        if asset.asset_class_path.asset_name != "Material":
            continue
            # print("skipped", str(asset.asset_name))
        # if asset["asset_class_path"]["asset_name"] == "Material" and asset["asset_name"].startswith(CONST.MM_PREFIX):
        # print(dir(asset))
        master_materials.append(asset.get_full_name())
    return master_materials


def create_material_instance_from_master(master_material_path: str, target_path: str = None) -> None:
    print(master_material_path)
    # / Script / Engine.Material / Game / MAT / MM / MM_sprite_v04.MM_sprite_v04:: None
    master_material = unreal.load_asset(
        master_material_path.replace("/Script/Engine.Material ",""),
        unreal.Material
    )
    if not master_material: return

    if not target_path:
        selected_paths = unreal.EditorUtilityLibrary.get_selected_path_view_folder_paths()
        if not selected_paths:
            return
        target_path = selected_paths[0]

    master_name = unreal.Paths.get_base_filename(master_material_path)
    instance_name = master_name.replace(CONST.MM_PREFIX, "MI_")+"_"+get_random_short_id(4)
    new_asset_path = unreal.Paths.combine([target_path, instance_name]).replace("/All", "")

    asset_tools = unreal.AssetToolsHelpers.get_asset_tools()
    factory = unreal.MaterialInstanceConstantFactoryNew()
    mi = asset_tools.create_asset(
        instance_name,
        target_path.replace("/All", ""),
        unreal.MaterialInstanceConstant,
        factory
    )
    parent = unreal.load_asset(
        master_material_path.replace("/Script/Engine.Material ", "").replace("/All", "")
    )
    mi.set_editor_property("parent", parent)
    unreal.log(CONST.LOG_PREFIX+"successfully created material instance: "+new_asset_path)

def register_master_material_menu():
    try:
        import register_menu
    except:
        return

    OWNER_NAME = "MM_Menu"
    mat_list = get_mm_from_folder(CONST.MM_PATH)
    sub_menu_data = {}
    for mp in mat_list:
        sub_menu_data[os.path.basename(mp).split(".")[-1]] = {
            "tooltip": "create material instance",
            "cmd": f"material_actions.create_material_instance_from_master('{mp}')"
        }
        # create_material_instance_from_master()
    menu_data = {"Material Actions": sub_menu_data}
    register_menu.DEFAULT_CONTEXT().register_context_menu_batch(menu_data, OWNER_NAME, CONST.SECTION_NAME)


# TODO :: not refreshing..
def unregister_master_material_menu(owner_name: str):

    tool_menus = unreal.ToolMenus.get()
    tool_menus.unregister_owner_by_name(owner_name)
    unreal.log(f"마스터 머터리얼 동적 메뉴가 등록 해제되었습니다. (Owner: {CONST.SECTION_NAME})")


# import uuid
# uuid.uuid4().int