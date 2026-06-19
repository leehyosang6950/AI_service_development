from transformers import pipeline
from deep_translator import GoogleTranslator


class PositionClassifier:
    def __init__(self):
        print("📥 AI 분류 모델 로드 중...")
        self.classifier = pipeline(
            "zero-shot-classification",
            model="facebook/bart-large-mnli"
        )
        self.candidate_labels = ["Backend", "Frontend"]
        # 한국어(ko) -> 영어(en) 번역기 초기화
        self.translator = GoogleTranslator(source='ko', target='en')

    def predict_position(self, bio_text: str):
        try:
            # [전처리] 한글 자기소개를 영어로 번역
            translated_text = self.translator.translate(bio_text)
            print(f"🔄 번역 전처리 결과: {translated_text}")
        except Exception:
            translated_text = bio_text

        # 영어로 번역된 텍스트로 AI 분석 수행
        result = self.classifier(translated_text, self.candidate_labels)
        best_label = result["labels"][0]
        best_score = result["scores"][0]

        return best_label, round(best_score, 4)