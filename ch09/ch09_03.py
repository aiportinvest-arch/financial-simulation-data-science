# 9장 자동 점검 리포트 — 코드 3
def send_report(send_mail, beat):
    send_mail()      # 실패하면 예외가 나고 아래로 가지 않는다
    beat()           # 발송 성공 뒤에만 '살아 있음'을 알린다
