import psutil
import smtplib
import time
from email.mime.text import MIMEText
from datetime import datetime

MY_EMAIL     = "rewatis087576@gmail.com"
APP_PASSWORD = "mwcjpdawhtbyejxc"
ALERT_TO     = "rewatis087576@gmail.com"

THRESHOLDS = {
    'cpu':  5,
    'ram':  85,
    'disk': 80
}

def send_alert(metric, value):
    ts  = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    msg = MIMEText(
        f"Alert triggered at {ts}\n\n"
        f"{metric.upper()} usage is at {value}%\n"
        f"Threshold: {THRESHOLDS[metric]}%"
    )
    msg['Subject'] = f"[Dashboard Alert] {metric.upper()} at {value}%"
    msg['From']    = MY_EMAIL
    msg['To']      = ALERT_TO

    with smtplib.SMTP('smtp.gmail.com', 587) as s:
        s.starttls()
        s.login(MY_EMAIL, APP_PASSWORD)
        s.send_message(msg)
    print(f"[{ts}] Alert sent — {metric.upper()} at {value}%")

alerted = {'cpu': False, 'ram': False, 'disk': False}

print("Alert monitor running... Press Ctrl+C to stop.\n")

while True:
    stats = {
        'cpu':  psutil.cpu_percent(interval=1),
        'ram':  psutil.virtual_memory().percent,
        'disk': psutil.disk_usage('C:\\').percent
    }

    for metric, value in stats.items():
        if value > THRESHOLDS[metric] and not alerted[metric]:
            send_alert(metric, value)
            alerted[metric] = True
        elif value <= THRESHOLDS[metric]:
            alerted[metric] = False

    print(f"CPU: {stats['cpu']}%  RAM: {stats['ram']}%  Disk: {stats['disk']}%")
    time.sleep(30)