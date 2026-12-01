terraform {
  backend "s3" {
    bucket         = "prod-terraform-state-vault"
    key            = "core/infrastructure.tfstate"
    region         = "us-east-1"
    dynamodb_table = "terraform-lock-table"
    encrypt        = true
  }
}