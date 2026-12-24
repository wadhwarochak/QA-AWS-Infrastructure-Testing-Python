# QA AWS Infrastructure Testing – Python

## Project Overview

A Python-based AWS Infrastructure Testing Framework designed to automate validation of AWS cloud resources using Boto3 and Pytest.

## Objectives

- Automate AWS infrastructure configuration validation.
- Validate AWS resources against expected configurations.
- Identify infrastructure misconfigurations.
- Generate automated test execution reports.
- Integrate infrastructure testing with GitHub Actions.

## Technology Stack

- Python
- Boto3
- Pytest
- AWS CloudFormation
- Pytest HTML
- GitHub Actions

## AWS Services in Scope

1. Amazon S3
2. Amazon EC2
3. AWS IAM
4. Amazon VPC
5. Amazon CloudWatch
6. Amazon RDS

## Project Architecture

Configuration → AWS Client → Infrastructure Validators → Pytest → Test Reports

## Project Structure

- config: Project configuration
- infrastructure: CloudFormation templates
- src: Reusable Python modules
- tests: AWS infrastructure test cases
- reports: Test execution reports
- documentation: Technical documentation

## Execution

Install dependencies:

```bash
pip install -r requirements.txt
```

Run tests:

```bash
pytest
```

Generate HTML report:

```bash
pytest --html=reports/report.html --self-contained-html
```

## Current Status

Project foundation and configuration validation are under development.

## Safety

Initial configuration tests run locally without modifying AWS resources. AWS infrastructure validation will use read-only operations wherever possible.