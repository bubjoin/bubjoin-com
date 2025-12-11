Python 3.12.3
sudo apt update
sudo apt install -y python3-pip python3-venv nginx git

mkdir ~/project-name
cd ~/project-name
python3 -m .venv venv
source .venv/bin/activate
pip install --upgrade pip
pip install fastapi uvicorn jinja2 python-multipart pillow user-agents

FastAPI local test
uvicorn main:app --host 0.0.0.0 --port 8000

EC2 - inbound - 80

sudo nano /etc/nginx/sites-available/project-name

server {
listen 80;
server_name _;

location / {
    proxy_pass http://127.0.0.1:8000;
    proxy_set_header Host $host;
    proxy_set_header X-Real-IP $remote_addr;
}  
}

sudo ln -s /etc/nginx/sites-available/project-name /etc/nginx/sites-enabled/
sudo rm /etc/nginx/sites-enabled/default
sudo systemctl restart nginx

sudo nano /etc/systemd/system/project-name.service

[Unit]
Description=Project-name FastAPI Service
After=network.target

[Service]
User=ubuntu
WorkingDirectory=/home/ubuntu/project-name
Environment="PATH=/home/ubuntu/project-name/.venv/bin"
ExecStart=/home/ubuntu/project-name/.venv/bin/uvicorn main:app --host 0.0.0.0 --port 8000

Restart=always
RestartSec=3

[Install]
WantedBy=multi-user.target

sudo systemctl daemon-reload
sudo systemctl enable project-name
sudo systemctl start project-name
sudo systemctl status project-name


HTTPS
sudo nano /etc/nginx/sites-available/project-name
_ -> site-name.com www.site-name.com
EC2 - inbound - 443

sudo apt install certbot python3-certbot-nginx -y
sudo certbot --nginx -d site-name.com -d www.site-name.com
