pipeline {
    agent any

    triggers {
        githubPush()
    }

    environment {
        DB_HOST = '192.186.10.19'
        SERVER_CREDS = credentials('server_cred')
    }

    options {
        skipDefaultCheckout(true)
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
                sh 'ls -ltr'
                echo 'Checkout completed.'
            }
        }

        stage('Setup') {
            steps {
                sh '''
                    python3 --version
                    python3 -m venv .venv
                    .venv/bin/python -m pip install -r requirements.txt
                '''

                echo "Database host: ${DB_HOST}"
                echo 'Setup completed.'
            }
        }

        stage('Validate Credentials') {
            steps {
                sh '''
                    set +x

                    if [ -z "$SERVER_CREDS_USR" ]; then
                        echo "Username is missing"
                        exit 1
                    fi

                    if [ -z "$SERVER_CREDS_PSW" ]; then
                        echo "Password is missing"
                        exit 1
                    fi

                    echo "Username loaded successfully"
                    echo "Password loaded successfully"
                '''
            }
        }

        stage('Test') {
            steps {
                sh '.venv/bin/python -m py_compile test.py'
                sh '.venv/bin/python test.py'
                echo 'Test completed.'
            }
        }
    }

    post {
        success {
            echo 'Pipeline executed successfully!'
        }

        failure {
            echo 'Pipeline failed. Check console output.'
        }
    }
}
