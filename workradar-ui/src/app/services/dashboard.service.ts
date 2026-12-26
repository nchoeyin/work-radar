import { HttpClient } from '@angular/common/http';
import { Injectable, inject } from '@angular/core';
import { Observable } from 'rxjs';

import { API_BASE_URL } from '../core/config';
import { Dashboard } from '../core/models';

@Injectable({ providedIn: 'root' })
export class DashboardService {
  private http = inject(HttpClient);

  get(): Observable<Dashboard> {
    return this.http.get<Dashboard>(`${API_BASE_URL}/dashboard`);
  }

  refresh(): Observable<Dashboard> {
    return this.http.post<Dashboard>(`${API_BASE_URL}/dashboard/refresh`, {});
  }
}
