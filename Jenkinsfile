pipeline{
    agent any
    stages{
        stage('checkout'){
            steps{
                checkout scm
            }
        }
        stage('Package'){
            steps{
                bat """
                pip install numpy
                """
            }
        }
        stage('Build'){
            steps{
                bat """
                python calculator.py > artifacts.txt
                """
            }
        }
    }
    post{
        always{
            archiveArtifacts artifacts: 'artifacts.txt', fingerprint: true, allowEmptyArchive: false
        }
    }
}
