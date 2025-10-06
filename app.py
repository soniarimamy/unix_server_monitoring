from model import models
from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def index():
    server_ip_a = models.get_server_info()
    cpu_usage, cpu_available, cpu_status, cpu_status_class = models.get_cpu_info()
    disk_total, disk_used, disk_free, disk_status, disk_status_class = models.get_hdd_info()
    ram_total, ram_used, ram_available, ram_status, ram_status_class = models.get_ram_info()

    return render_template(
        'index.html',
        server_ip=server_ip_a,
        ram_total=ram_total, ram_used=ram_used, ram_available=ram_available, ram_status=ram_status, ram_status_class=ram_status_class,
        disk_total=disk_total, disk_used=disk_used, disk_free=disk_free, disk_status=disk_status, disk_status_class=disk_status_class,
        cpu_usage=cpu_usage, cpu_available=cpu_available, cpu_status=cpu_status, cpu_status_class=cpu_status_class,
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
