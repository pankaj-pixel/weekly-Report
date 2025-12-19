COMMENT_CHAR = '/'


class EQS:
    @classmethod
    def comment(cls, comment_char=COMMENT_CHAR):
        return '\n{} BTS STATE HANDLING'.format(comment_char)

    @classmethod
    def command(cls, bts_id, state='U', fho_time=30):
        pars = {
            'BTS_ID': bts_id,
            'STATE': state,
            'FHO_TIME': fho_time
        }
        if state == 'U':
            cmd = 'ZZEQS:BTS={BTS_ID}:{STATE};'
        else:
            cmd = 'ZZEQS:BTS={BTS_ID}:{STATE}:FHO,{FHO_TIME};'
        return cmd.format(**pars)


class ERS:
    @classmethod
    def comment(cls, comment_char=COMMENT_CHAR):
        return '\n{} TRX STATE HANDLING'.format(comment_char)

    @classmethod
    def command(cls, bts_id, trx_id, state='U'):
        pars = {
            'BTS_ID': bts_id,
            'TRX_ID': trx_id,
            'STATE': state
        }
        cmd = 'ZZERS:BTS={BTS_ID},TRX={TRX_ID}:{STATE};'
        return cmd.format(**pars)


class EFS:
    @classmethod
    def comment(cls, comment_char=COMMENT_CHAR):
        return '\n{} BCF STATE HANDLING'.format(comment_char)

    @classmethod
    def command(cls, bcf_id, state='U'):
        pars = {
            'BCF_ID': bcf_id,
            'STATE': state
        }
        cmd = 'ZZEFS:{BCF_ID}:{STATE};'
        return cmd.format(**pars)


class EQV:
    @classmethod
    def comment(cls, comment_char=COMMENT_CHAR):
        return '\n{} MODIFY BTS GPRS PARAMETERS'.format(comment_char)

    @classmethod
    def command(cls, bts_id, gena='Y'):
        pars = {
            'BTS_ID': bts_id,
            'GENA': gena
        }
        cmd = 'ZZEQV:BTS={BTS_ID}:GENA={GENA};'
        return cmd.format(**pars)


class ERD:
    @classmethod
    def comment(cls, comment_char=COMMENT_CHAR):
        return '\n{} DELETE TRX'.format(comment_char)

    @classmethod
    def command(cls, bts_id, trx_id):
        pars = {
            'BTS_ID': bts_id,
            'TRX_ID': trx_id
        }
        cmd = 'ZZERD:BTS={BTS_ID},TRX={TRX_ID};'
        return cmd.format(**pars)


class OYX:
    @classmethod
    def comment(cls, comment_char=COMMENT_CHAR):
        return '\n{} CREATE SCTP'.format(comment_char)

    @classmethod
    def command(cls, name, user='IUA', role='S', par_set='ATUK', bcsu_id=0):
        pars = {
            'NAME': name,
            'USER': user,
            'ROLE': role,
            'PAR_SET': par_set,
            'BCSU_ID': bcsu_id
        }
        cmd = 'ZZOYX:{NAME}:{USER}:{ROLE}:BCSU,{BCSU_ID}:{PAR_SET}:;'
        return cmd.format(**pars)


class OYP:
    @classmethod
    def comment(cls, comment_char=COMMENT_CHAR):
        return '\n{} MANAGE SCTP'.format(comment_char)

    @classmethod
    def command(cls, name, trs_ip, oam_ip, user='IUA', port=0, mask=30):
        pars = {
            'NAME': name,
            'OAM_IP': oam_ip,
            'TRS_IP': trs_ip,
            'USER': user,
            'PORT': port,
            'MASK': mask
        }
        cmd = 'ZZOYP:{USER}:{NAME}:"{OAM_IP}",,{PORT}:' \
              '"{TRS_IP}",{MASK},,,{PORT}:;'
        return cmd.format(**pars)


class OYV:
    @classmethod
    def comment(cls, comment_char=COMMENT_CHAR):
        return '\n{} OUTPUT SCTP'.format(comment_char)

    @classmethod
    def command(cls, name, user='IUA', state='A'):
        pars = {
            'NAME': name,
            'USER': user,
            'STATE': state
        }
        cmd = 'ZZOYV:{USER}:NAME={NAME}:{STATE};'
        return cmd.format(**pars)


class OYY:
    @classmethod
    def comment(cls, comment_char=COMMENT_CHAR):
        return '\n{} DELETE SCTP'.format(comment_char)

    @classmethod
    def command(cls, name, user='IUA'):
        pars = {
            'NAME': name,
            'USER': user
        }
        cmd = 'ZZOYY:{USER}:{NAME};'
        return cmd.format(**pars)


class OYS:
    @classmethod
    def comment(cls, comment_char=COMMENT_CHAR):
        return '\n{} SCTP STATE HANDLING'.format(comment_char)

    @classmethod
    def command(cls, name, user='IUA', state='ACT'):
        pars = {
            'NAME': name,
            'USER': user,
            'STATE': state
        }
        cmd = 'ZZOYS:{USER}:{NAME}:{STATE};'
        return cmd.format(**pars)


class DWP:
    @classmethod
    def comment(cls, comment_char=COMMENT_CHAR):
        return '\n{} CREATE LAPD'.format(comment_char)

    @classmethod
    def command(cls, name, d_name=None, bcsu_id=0, sapi=62, tei=1):
        pars = {
            'NAME': name,
            'D_NAME': name[-5:] if d_name is None else d_name,
            'BSCU_ID': bcsu_id,
            'SAPI': sapi,
            'TEI': tei
        }
        cmd = 'ZZDWP:{D_NAME}:BCSU,{BSCU_ID}:{SAPI},{TEI}:{NAME},0:;'
        return cmd.format(**pars)


class DWD:
    @classmethod
    def comment(cls, comment_char=COMMENT_CHAR):
        return '\n{} DELETE LAPD'.format(comment_char)

    @classmethod
    def command(cls, name, d_name=None):
        pars = {
            'NAME': name,
            'D_NAME': name[-5:] if d_name is None else d_name
        }
        cmd = 'ZZDWD:{D_NAME};'
        return cmd.format(**pars)


class EFM:
    @classmethod
    def comment(cls, comment_char=COMMENT_CHAR):
        return '\n{} MODIFY BCF'.format(comment_char)

    @classmethod
    def command(cls, bcf_id, dname, etpgid, trs_ip, mask, **kwargs):
        all_args = kwargs
        all_args.update({
            'BCF_ID': bcf_id,
            'DNAME': dname,
            'ETPGID': etpgid,
            'BCUIP': trs_ip,
            'SMCUP': mask,
            'BMIP': trs_ip,
            'SMMP': mask
        })

        modify_dname_only = (any(
            [etpgid is None, trs_ip is None, mask is None]
        ) and dname is not None)

        modify_pars_only = dname is None

        if modify_dname_only:
            cmd = 'ZZEFM:{BCF_ID}:DNAME={DNAME};'
        elif modify_pars_only:
            cmd = 'ZZEFM:{BCF_ID}:::QOSA={QOSA}:' \
                  'ETPGID={ETPGID},ULTS={ULTS},PACC={PACC},ULCIR={ULCIR},' \
                  'DLCIR={DLCIR},BCUIP="{BCUIP}",SMCUP={SMCUP},' \
                  'BMIP="{BMIP}",SMMP={SMMP};'
        else:
            cmd = 'ZZEFM:{BCF_ID}:AICT={AICT},DNAME={DNAME},::QOSA={QOSA}:' \
                  'ETPGID={ETPGID},ULTS={ULTS},PACC={PACC},ULCIR={ULCIR},' \
                  'DLCIR={DLCIR},BCUIP="{BCUIP}",SMCUP={SMCUP},' \
                  'BMIP="{BMIP}",SMMP={SMMP};'
        return cmd.format(**all_args)


class ERC:
    @classmethod
    def comment(cls, comment_char=COMMENT_CHAR):
        return '\n{} CREATE TRX'.format(comment_char)

    @classmethod
    def command(cls, bts_id, trx_id, arfcn, d_name, pref='N', gtrx='Y', tsc=0,
                ch0='TCHF', ch1='TCHF', ch2='TCHF', ch3='TCHF', ch4='TCHF',
                ch5='TCHF', ch6='TCHF', ch7='TCHF'):
        pars = {
            'BTS_ID': bts_id,
            'TRX_ID': trx_id,
            'FREQ': arfcn,
            'D_NAME': d_name,
            'PREF': pref,
            'GTRX': gtrx,
            'TSC': tsc,
            'CH0': ch0,
            'CH1': ch1,
            'CH2': ch2,
            'CH3': ch3,
            'CH4': ch4,
            'CH5': ch5,
            'CH6': ch6,
            'CH7': ch7
        }
        cmd = 'ZZERC:BTS={BTS_ID},TRX={TRX_ID}:PREF={PREF},GTRX={GTRX}:' \
              'FREQ={FREQ},TSC={TSC},:DNAME={D_NAME}:CH0={CH0},CH1={CH1},' \
              'CH2={CH2},CH3={CH3},CH4={CH4},CH5={CH5},CH6={CH6},CH7={CH7};'
        return cmd.format(**pars)


class DSB:
    @classmethod
    def comment(cls, comment_char=COMMENT_CHAR):
        return '\n{} OUTPUT LAPD'.format(comment_char)

    @classmethod
    def command(cls, pcm):
        pars = {
            'PCM': pcm
        }
        cmd = 'ZZDSB:::PCM={PCM};'
        return cmd.format(**pars)


class DSD:
    @classmethod
    def comment(cls, comment_char=COMMENT_CHAR):
        return '\n{} DELETE LAPD'.format(comment_char)

    @classmethod
    def command(cls, d_name):
        pars = {
            'D_NAME': d_name
        }
        cmd = 'ZZDSD:{D_NAME};'
        return cmd.format(**pars)


class QRU:
    @classmethod
    def comment(cls, comment_char=COMMENT_CHAR):
        return '\n{} CONFIGURE IP BASED ROUTE'.format(comment_char)

    @classmethod
    def command(cls, bts_id, action='MOD', tsir=1000000, cac=10000, sbr=1000,
                dcnbr=100, status='ON'):
        route_id = 1000 + bts_id
        pars = {
            'ROUTE': route_id,
            'ACTION': action,
            'LABEL': 'IUBIPBR{}'.format(route_id),
            'TSIR': tsir,
            'CAC': cac,
            'SBR': sbr,
            'DCNBR': dcnbr,
            'STATUS': status
        }
        cmd = 'ZZQRU:{ACTION}:{ROUTE},"{LABEL}":{TSIR}:{CAC}:{SBR}:{DCNBR}:' \
              '{STATUS};'
        return cmd.format(**pars)


class QRC:
    @classmethod
    def comment(cls, comment_char=COMMENT_CHAR):
        return '\n{} CREATE STATIC ROUTE'.format(comment_char)

    @classmethod
    def command(cls, bts_id, ip, unit_type='NPGEP', unit_id=14,
                vlan_id='VL701'):
        id = 1000 + bts_id
        pars = {
            'ID': id,
            'IPV4': ip,
            'UNIT_TYPE': unit_type,
            'UNIT_ID': unit_id,
            'VLAN_ID': vlan_id
        }
        cmd = 'ZZQRC:{UNIT_TYPE},{UNIT_ID}:{VLAN_ID}:IPV4={IPV4}:ID={ID};'
        return cmd.format(**pars)


class YGS:
    @classmethod
    def comment(cls, comment_char=COMMENT_CHAR):
        return '\n{} BFD HANDLING'.format(comment_char)

    @classmethod
    def command(cls, bts_id, local_ip, remote_ip, action='C',
                unit_type='NPGEP', unit_id=14, prof=1, mode=0):
        id = 1000 + bts_id
        pars = {
            'ID': id,
            'LOCAL_IP': local_ip,
            'REMOTE_IP': remote_ip,
            'ACTION': action,
            'UNIT_TYPE': unit_type,
            'UNIT_ID': unit_id,
            'PROF': prof,
            'MODE': mode
        }
        if local_ip is None:
            cmd = 'ZZYGS:{ACTION}:{UNIT_TYPE},{UNIT_ID},{ID}:MODE={MODE};'
        else:
            cmd = 'ZZYGS:{ACTION}:{UNIT_TYPE},{UNIT_ID},{ID},{LOCAL_IP},' \
                  '{REMOTE_IP}:PROF={PROF}:ROUTE={ID};'
        return cmd.format(**pars)


class DTC:
    @classmethod
    def comment(cls, comment_char=COMMENT_CHAR):
        return '\n{} MODIFY LAPD STATE'.format(comment_char)

    @classmethod
    def command(cls, d_name, state='AD'):
        pars = {
            'D_NAME': d_name,
            'STATE': state
        }
        cmd = 'ZZDTC:{D_NAME}:{STATE};'
        return cmd.format(**pars)
