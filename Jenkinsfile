
pipeline {
    agent any

    options {
        skipDefaultCheckout()
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
                sh 'ls -ltr'
            }
        }

        stage('Setup') {
            steps {
                sh '''
                    python3 --version
                    python3 -m venv .venv

                    .venv/bin/python -m pip install --upgrade pip

                    .venv/bin/python -m pip install -r requirements.txt

                    .venv/bin/python -m pip list
                '''
            }
        }

        stage('Test') {
            steps {
                sh '''
                    .venv/bin/python -m pytest -v --junitxml=test-results.xml
                '''

                echo "Commit ID: ${env.GIT_COMMIT}"
            }
        }

        stage('Deployment') {
            input {
                message "Do you want to deploy the application?"
                ok "yes"
            }

            steps {
                echo 'Deployment approved'
                echo 'Deploying application'
            }
        }
    }

    post {
        always {
            junit testResults: 'test-results.xml',
                  allowEmptyResults: true
        }

        success {
            echo 'Pipeline completed successfully'
        }

        failure {
            echo 'Pipeline failed. Check console output'
        }
    }
}
