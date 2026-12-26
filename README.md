# Banking App — Docker, Kubernetes & AWS EKS

A simple banking application containerized with Docker and deployed to Amazon EKS (Elastic Kubernetes Service), with infrastructure provisioned by Terraform and CI/CD via GitHub Actions.

## Architecture

```
GitHub Actions  ->  Docker image  ->  Amazon ECR  ->  Amazon EKS
                                                        |
                                          Deployment (2 replicas)
                                                        |
                                          Service -> Ingress (AWS ALB)
```

## Project Structure

```
.
├── app.py                          # Simple banking app (Python, port 8080, /health endpoint)
├── Dockerfile                      # Container image definition
├── k8s/
│   ├── deployment.yaml             # 2 replicas, health probes, resource limits
│   ├── service.yaml                # ClusterIP service (80 -> 8080)
│   └── ingress.yaml                # AWS ALB ingress (internet-facing)
├── terraform/
│   └── main.tf                     # VPC, EKS cluster, node group, ECR repository
└── .github/workflows/
    └── ci-cd.yml                   # Build, test, push to ECR, deploy to EKS
```

## Run Locally with Docker

```bash
docker build -t banking-app .
docker run -p 8080:8080 banking-app
curl http://localhost:8080/health
```

## Provision AWS Infrastructure (Terraform)

```bash
cd terraform
terraform init
terraform plan
terraform apply
```

This creates a VPC, an EKS cluster (`banking-eks`) with a managed node group, and an ECR repository (`banking-app`).

> Note: EKS, NAT Gateway and ALB incur AWS costs. Run `terraform destroy` when finished.

## Deploy to Kubernetes

```bash
aws eks update-kubeconfig --name banking-eks --region us-east-1
# First update the image in k8s/deployment.yaml with your ECR image URI
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
kubectl apply -f k8s/ingress.yaml
kubectl get pods,svc,ingress
```

The Ingress uses the AWS Load Balancer Controller, so install it on the cluster before applying `ingress.yaml`.

## CI/CD (GitHub Actions)

On every push / pull request to `main`, the workflow builds the Docker image and runs a smoke test against `/health`.

To enable deployment to EKS:

1. Add repository secrets `AWS_ACCESS_KEY_ID` and `AWS_SECRET_ACCESS_KEY`.
2. Set repository variable `DEPLOY_ENABLED` to `true`.

The deploy job then pushes the image to Amazon ECR and applies the Kubernetes manifests to EKS.

## Tech Stack

Docker · Kubernetes · Amazon EKS · Amazon ECR · AWS ALB · Terraform · GitHub Actions · Python
