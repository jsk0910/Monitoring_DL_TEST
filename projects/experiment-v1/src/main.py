import os
import time
import json
import urllib.request
import wandb # [NEW]

# --- 슬랙 전송 함수 (재사용) ---
def send_slack(msg):
    webhook_url = os.environ.get("SLACK_WEBHOOK_URL")
    if not webhook_url: return
    
    payload = {"text": msg}
    req = urllib.request.Request(
        webhook_url, 
        data=json.dumps(payload).encode("utf-8"), 
        headers={"Content-Type": "application/json"}
    )
    try:
        urllib.request.urlopen(req)
    except Exception:
        pass

# --- 메인 학습 로직 ---
if __name__ == "__main__":
    # 1. WandB 초기화
    wandb.init(project="lcft-research", name="experiment-v1")
    
    print("🧪 실험 시작")
    send_slack("🚀 [Start] 학습이 시작되었습니다. (WandB 기록 중)")

    # 가상 학습 루프
    epochs = 10
    best_loss = float('inf')

    for epoch in range(epochs):
        # ... (학습 코드) ...
        current_loss = 1.0 / (epoch + 1) # 예시 손실값
        current_acc = 0.5 + (epoch * 0.05) # 예시 정확도

        # 2. WandB 로깅 (실시간 그래프)
        wandb.log({"loss": current_loss, "accuracy": current_acc})
        print(f"Epoch {epoch+1}: Loss={current_loss:.4f}, Acc={current_acc:.4f}")

        # [NEW] 3. 특정 이벤트 감지 시 슬랙 알림
        # 예: 정확도가 90%를 넘었을 때 '대박' 알림
        if current_acc > 0.9 and current_acc < 0.95: # 중복 방지 로직 필요
             send_slack(f"🔥 [Event] 모델 정확도가 90%를 돌파했습니다! (Current: {current_acc:.2f})")
        
        # 예: Loss가 너무 안 떨어질 때(발산) '경고' 알림
        if current_loss > 5.0:
             send_slack("⚠️ [Warning] Loss가 발산하고 있습니다. 학습을 중단하세요.")
             break

        time.sleep(1)

    send_slack(f"✅ [Finish] 학습 완료. 최종 정확도: {current_acc:.4f}")
    wandb.finish()