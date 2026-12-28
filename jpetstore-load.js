import http from 'k6/http';
import { check, sleep } from 'k6';
 
export const options = {
  stages: [
  { duration: '30s', target: 10 },
  { duration: '90s', target: 10 },
  ],
  thresholds: {
  http_req_failed: ['rate<0.01'],
  http_req_duration: ['p(95)<2000'],
  },
};
 
export default function () {
  const response = http.get('http://127.0.0.1:8080/jpetstore/catalog');
  check(response, { 'HTTP status is 200': (r) => r.status === 200 });
  sleep(1);
}
