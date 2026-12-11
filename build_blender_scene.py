"""
2단계: Blender 씬 빌드

mosaic_data.json 을 읽어 Blender 씬에 모자이크 평면을 만든다.

준비:
    블렌드 파일, mosaic_data.json, 이미지 폴더(event_person/ 등)를 같은 폴더에 둔다.
    blender_mosaic/ 패키지는 이 스크립트와 같은 폴더(또는 블렌드 파일 폴더)에 둔다.

실행 방법 1) Blender 텍스트 에디터에서 이 파일을 열고 Run Script
실행 방법 2) blender scene.blend --python build_blender_scene.py
"""

import importlib
import os
import sys
from typing import List

import bpy

PACKAGE_NAME = "blender_mosaic"


def candidate_directories() -> List[str]:
    """blender_mosaic 패키지를 찾아볼 폴더 목록 (우선순위 순)."""
    directories: List[str] = []

    script_path = globals().get("__file__")
    if script_path:
        directories.append(os.path.dirname(os.path.abspath(script_path)))

    if bpy.data.filepath:
        directories.append(os.path.dirname(bpy.data.filepath))

    directories.append(os.getcwd())
    return directories


def ensure_package_importable() -> str:
    """패키지가 있는 폴더를 sys.path 에 추가하고 그 폴더를 반환한다."""
    for directory in candidate_directories():
        if os.path.isdir(os.path.join(directory, PACKAGE_NAME)):
            if directory not in sys.path:
                sys.path.insert(0, directory)
            return directory

    raise ModuleNotFoundError(
        f"'{PACKAGE_NAME}' 폴더를 찾을 수 없습니다. "
        f"이 스크립트나 블렌드 파일과 같은 폴더에 두세요. 확인한 폴더: {candidate_directories()}"
    )


def reload_package():
    """Blender 를 재시작하지 않아도 수정한 코드가 반영되도록 하위 모듈을 의존성 순서대로 다시 읽는다."""
    package = importlib.import_module(PACKAGE_NAME)
    package = importlib.reload(package)

    for name in package.SUBMODULES:
        module_name = f"{PACKAGE_NAME}.{name}"
        if module_name in sys.modules:
            importlib.reload(sys.modules[module_name])
        else:
            importlib.import_module(module_name)

    return sys.modules[f"{PACKAGE_NAME}.runner"]


if __name__ == "__main__":
    ensure_package_importable()
    runner = reload_package()
    runner.set_start_frame()  # ① 먼저 프레임 이동
    runner.main()
