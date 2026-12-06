terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 6.0"
    }
  }
}

provider "aws" {
  region = "eu-north-1"
}

variable "my_ip" {
  description = "My public IP address in CIDR format"
  type        = string
}

resource "aws_security_group" "ai_assistant_sg" {
  name        = "ai-english-assistant-sg"
  description = "Security group for AI English Assistant"
  vpc_id      = "vpc-0ef9971e9c87ed748"

  ingress {
    description = "SSH from my IP"
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = [var.my_ip]
  }

  ingress {
    description = "Public HTTP"
    from_port   = 80
    to_port     = 80
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }

  tags = {
    Name = "ai-english-assistant-sg"
  }
}

resource "aws_instance" "ai_assistant" {
  ami                         = "ami-05b026c6eac63e77b"
  instance_type               = "t3.micro"
  key_name                    = "level3-key"
  associate_public_ip_address = true

  vpc_security_group_ids = [
    aws_security_group.ai_assistant_sg.id
  ]

  root_block_device {
    volume_size           = 8
    volume_type           = "gp3"
    encrypted             = true
    delete_on_termination = true
  }

  metadata_options {
    http_tokens = "required"
  }

  tags = {
    Name    = "ai-english-assistant"
    Project = "APL-Week49"
  }
}

output "public_ip" {
  value = aws_instance.ai_assistant.public_ip
}

output "website_url" {
  value = "http://${aws_instance.ai_assistant.public_ip}"
}
