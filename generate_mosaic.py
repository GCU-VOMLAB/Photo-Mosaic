"""
1단계: 모자이크 배치 정보(JSON) 생성

사용법:
    python generate_mosaic.py \
        --target_image ./character/chunga-resize.png \
        --event event_person \
        --background jeju_highres_blurred_yolo \
        --grid-size 12 --threshold 30 --output ./mosaic_data.json

select_person.txt (현재 작업 디렉토리)에 적힌 파일은 모자이크에 반드시 포함된다.
"""

from mosaic_generator.cli import main

if __name__ == "__main__":
    main()
