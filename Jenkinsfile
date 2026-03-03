pipeline {
    agent any

    environment {
        VENV = "venv"
    }

    options {
        timestamps()
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Setup Python Environment') {
            steps {
                sh '''
                    python3 --version
                    python3 -m venv $VENV
                    . $VENV/bin/activate
                    pip install --upgrade pip
                    pip install -r requirements.txt
                '''
            }
        }

        stage('Install Playwright Browsers') {
            steps {
                sh '''
                    . $VENV/bin/activate
                    playwright install --with-deps
                '''
            }
        }

        stage('Run Pytest') {
            steps {
                sh '''
                    . $VENV/bin/activate
                    pytest tests/ \
                        --browser chromium \
                        --headless \
                        --html=report.html \
                        --self-contained-html \
                        --junitxml=results.xml
                '''
            }
        }
    }

    post {
        always {
            junit 'results.xml'
            archiveArtifacts artifacts: 'report.html', allowEmptyArchive: true
        }
    }
}