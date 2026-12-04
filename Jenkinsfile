pipeline {
    agent any

    environment {
        SERVER_CREDS = credentials('server-creds')
    }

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
                echo "The server cred is : ${SERVER_CREDS}"
            }
        }

        stage('Test') {
            steps {
                sh '''
                    .venv/bin/python -m pytest -v --junitxml=test-results.xml
                '''
                echo "Commit ID: ${env.GIT_COMMIT}"
                echo "server user is : ${SERVER_CREDS_USR}"
                echo "server password is : ${SERVER_CREDS_PSW}"
            }
        }
        stage('Deployment') {
            input {
                message "Do you want to deploy the application?"
                ok "yes"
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