pipeline {
    agent any

    environment {
        VENV = "venv"
    }

    stages {
        stage('Setup Python Environment') {
            steps {
                bat '''
                    python -m venv %VENV%
                    %VENV%\\Scripts\\activate
                    pip install --upgrade pip
                    pip install -r requirements.txt
                '''
            }
        }

        stage('Install Playwright Browsers') {
            steps {
                bat '''
                    %VENV%\\Scripts\\activate
                    playwright install
                '''
            }
        }

        stage('Run Pytest') {
            steps {
                bat '''
                    %VENV%\\Scripts\\activate
                    pytest tests/ --browser chromium --headless --html=report.html --junitxml=results.xml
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