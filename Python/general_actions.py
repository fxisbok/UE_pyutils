import os
import datetime

import unreal

def backup_selected_assets():
    # 1. 현재 선택된 에셋 가져오기
    selected_assets = unreal.EditorUtilityLibrary.get_selected_assets()

    if not selected_assets:
        unreal.log_warning("선택된 에셋이 없습니다.")
        return

    asset_tools = unreal.AssetToolsHelpers.get_asset_tools()
    editor_asset_lib = unreal.EditorAssetLibrary()

    # 타임스탬프 생성 (예: 20231027_143005)
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")

    for asset in selected_assets:
        # 에셋 정보 추출
        asset_path = asset.get_path_name().split('.')[0]  # 에셋의 전체 경로
        asset_name = asset.get_name()  # 에셋 이름
        package_path = unreal.Paths.get_path(asset_path)  # 에셋이 속한 폴더 경로

        # 2. backups 디렉토리 경로 설정
        backup_dir = os.path.join(package_path, "backups").replace("\\", "/")

        # 폴더가 없으면 생성
        if not editor_asset_lib.does_directory_exist(backup_dir):
            editor_asset_lib.make_directory(backup_dir)
            unreal.log(f"백업 폴더 생성됨: {backup_dir}")

        # 3. 새로운 에셋 경로 설정 (이름 + 타임스탬프)
        new_asset_name = f"{asset_name}_{timestamp}"
        dest_path = f"{backup_dir}/{new_asset_name}"

        # 에셋 복사 실행
        duplicated_asset = asset_tools.duplicate_asset(new_asset_name, backup_dir, asset)

        if duplicated_asset:
            unreal.log(f"성공: {asset_name} -> {dest_path}")
        else:
            unreal.log_error(f"실패: {asset_name} 복사에 실패했습니다.")


# # 함수 실행
# backup_selected_assets()