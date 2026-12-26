import { HttpClient } from '@angular/common/http';
import { Injectable, inject } from '@angular/core';
import { Observable } from 'rxjs';

import { API_BASE_URL } from '../core/config';
import { SourceKind, SyncStatus } from '../core/models';

@Injectable({ providedIn: 'root' })
export class SyncStatusService {
  private http = inject(HttpClient);

  list(): Observable<SyncStatus[]> {
    return this.http.get<SyncStatus[]>(`${API_BASE_URL}/sync-status`);
  }

  retry(source: SourceKind): Observable<SyncStatus> {
    return this.http.post<SyncStatus>(`${API_BASE_URL}/sync-status/${source}/retry`, {});
  }
}
