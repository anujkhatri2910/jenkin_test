pipeline {
    agent any

    stages {

        stage('Environment Check') {
            steps {
                sh 'whoami'
                sh 'python3 --version'
                sh 'git --version'
            }
        }

        stage('Build') {
            steps {
                echo 'Building application'
            }
        }

        stage('Test') {
            steps {
                sh 'python3 -c "assert 2 + 2 == 4"'
            }
        }

        stage('Deploy') {
            steps {
                echo 'Simulating application deployment'
            }
        }
    }

    post {
        success {
            echo 'Pipeline completed successfully'
        }

        failure {
            echo 'Pipeline failed'
        }
    }
}