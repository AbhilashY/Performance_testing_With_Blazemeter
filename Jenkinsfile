pipeline {
  agent any
  stages {
    stage('Checkout') {
      steps { checkout scm }
    }
    stage('Start API') {
      steps {
        sh '''
          python3 -m venv .venv
          . .venv/bin/activate
          pip install -r app/requirements.txt
          python app/app.py &
          for i in $(seq 1 30); do
            curl -sf http://127.0.0.1:8000/health && break
            sleep 1
          done
        '''
      }
    }
    stage('Performance Test (Taurus)') {
      steps {
        sh '''
          pip install --user bzt || true
          ~/.local/bin/bzt tests/performance/taurus-local.yml -o scenarios.basic.properties.BASE_URL=http://127.0.0.1:8000
        '''
      }
    }
  }
  post {
    always {
      archiveArtifacts artifacts: 'artifacts/**', fingerprint: true
    }
  }
}
